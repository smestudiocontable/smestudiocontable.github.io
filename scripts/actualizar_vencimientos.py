#!/usr/bin/env python3
"""Actualiza la sección de vencimientos de index.html con la agenda de ARCA.

Lee el XML que usa la propia página de ARCA (afip.gob.ar/vencimientos) y
reescribe solo el bloque entre <!-- VENCIMIENTOS:INICIO ... --> y
<!-- VENCIMIENTOS:FIN -->, más el título "Agenda de ARCA · <mes> <año>".
Si ARCA todavía publica un mes anterior al que ya muestra la página, o no se
puede leer, no toca nada.
"""
import html
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter

ARCHIVO = "index.html"
URL = "https://www.afip.gob.ar/vencimientos/xml/vencimientos.xml"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
OMITIR = {"bienes personales"}          # tarjetas que no se muestran
NOMBRES = {                            # título en ARCA -> título en la página
    "empleadores": "Empleadores (F. 931)",
    "casas particulares": "Casas particulares",
}
SUBTITULO_AGRUPADO = {"casas particulares": "Aportes y contribuciones"}
# Cambios de fecha dispuestos por ARCA que el XML puede tardar en reflejar.
# (mes "MM/AAAA", palabra del título, terminación de CUIT, fecha vieja, fecha nueva)
AJUSTES = [
    # RG 5934/2026: IVA de CUIT 8 y 9 de diciembre 2026 pasa del 24 al 23.
    ("12/2026", "iva", "8 y 9", "24/12", "23/12"),
]


def limpiar(t):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t or ""))).strip()


def cuit(t):
    t = limpiar(t)
    if t.lower() in ("todos", "todas"):
        return "Todas"
    partes = [p.strip() for p in re.split(r"[-,\s]+", t) if p.strip()]
    if len(partes) > 1 and all(p.isdigit() for p in partes):
        return ", ".join(partes[:-1]) + " y " + partes[-1]
    return t


def acortar(sub):
    """Subtítulos cortos, para que entren en un renglón."""
    if re.match(r"(?i)presentaci[oó]n y pago de (la )?declaraci[oó]n jurada$", sub):
        return "Declaración jurada y pago"
    m = re.match(r"(?i)(\d+)\.?\s*(er|do|ro|to|vo|no|mo)\s+anticipo", sub)
    if m:
        return f"{m[1]}.{m[2].lower()} anticipo"
    return sub


def leer_items(xml):
    items = []
    for it in ET.fromstring(xml).iter("item"):
        titulo = limpiar(it.findtext("titulo"))
        desc = it.findtext("descripcion") or ""
        sub = acortar(limpiar(desc.split("<table")[0]))
        filas = []
        for tr in re.findall(r"<tr>(.*?)</tr>", desc, re.S):
            tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
            if len(tds) >= 2:
                m = re.search(r"(\d{2})/(\d{2})/(\d{4})", tds[1])
                if m:
                    filas.append((cuit(tds[0]), m))
        if titulo and filas:
            items.append((titulo, sub, filas))
    return items


def armar(items):
    grupos = {}
    for titulo, sub, filas in items:
        clave = titulo.lower()
        if clave in OMITIR:
            continue
        grupos.setdefault(clave, []).append((titulo, sub, filas))

    tarjetas = []
    for clave, lista in grupos.items():
        nombre = NOMBRES.get(clave, lista[0][0])
        if len(lista) == 1:
            _, sub, filas = lista[0]
            filas_txt = [(c, f"{m[1]}/{m[2]}") for c, m in filas]
        else:
            sub = SUBTITULO_AGRUPADO.get(clave, lista[0][1])
            filas_txt = []
            for _, s, filas in lista:
                etiqueta = re.sub(r"\s*\(.*?\)", "", s).strip()
                for c, m in filas:
                    filas_txt.append((f"{etiqueta} · {c.lower()}" if etiqueta else c, f"{m[1]}/{m[2]}"))
        primera = min((m[3], m[2], m[1]) for _, _, fs in lista for _, m in fs)
        for mes_aj, palabra, term, vieja, nueva in AJUSTES:
            if palabra in nombre.lower() and vieja.split("/")[1] + "/" + str(primera[0]) == mes_aj:
                filas_txt = [(a, nueva if a == term and b == vieja else b) for a, b in filas_txt]
        cuerpo = "".join(f"<tr><td>{html.escape(a)}</td><td>{b}</td></tr>" for a, b in filas_txt)
        tarjetas.append((primera, (
            f'        <article class="card venc"><h3>{html.escape(nombre)}</h3>'
            f'<p class="sub">{html.escape(sub)}</p><table><thead><tr><th>Terminación de CUIT</th>'
            f'<th>Vence</th></tr></thead><tbody>{cuerpo}</tbody></table></article>')))
    tarjetas.sort(key=lambda t: t[0])
    return [t for _, t in tarjetas]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    xml = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    items = leer_items(xml)
    if not items:
        sys.exit("El XML de ARCA no trajo vencimientos; no toco nada.")

    mes_anio = Counter((int(m[3]), int(m[2])) for _, _, fs in items for _, m in fs).most_common(1)[0][0]
    anio, mes = mes_anio

    texto = open(ARCHIVO, encoding="utf-8").read()
    actual = re.search(r"Agenda de ARCA · (\w+) (\d{4})", texto)
    if actual and actual[1] in MESES:
        if (int(actual[2]), MESES.index(actual[1]) + 1) > (anio, mes):
            print(f"ARCA todavía muestra {MESES[mes-1]} {anio}; la página ya tiene {actual[1]} {actual[2]}. No toco nada.")
            return

    bloque = re.search(r'(<!-- VENCIMIENTOS:INICIO[^>]*-->\n\s*<div class="grid g3">\n)(.*?)(\n\s*</div>\n\s*<!-- VENCIMIENTOS:FIN -->)', texto, re.S)
    if not bloque:
        sys.exit("No encontré los marcadores VENCIMIENTOS:INICIO / VENCIMIENTOS:FIN")
    tarjetas = armar(items)
    texto = texto[:bloque.start(2)] + "\n".join(tarjetas) + texto[bloque.end(2):]
    texto = re.sub(r"Agenda de ARCA · \w+ \d{4}", f"Agenda de ARCA · {MESES[mes-1]} {anio}", texto, count=1)
    open(ARCHIVO, "w", encoding="utf-8").write(texto)
    print(f"Vencimientos de {MESES[mes-1]} {anio}: {len(tarjetas)} tarjetas.")


if __name__ == "__main__":
    main()
