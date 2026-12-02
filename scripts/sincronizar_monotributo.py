#!/usr/bin/env python3
"""Baja de ARCA el cuadro de categorías del Monotributo vigente y lo guarda en
herramientas/monotributo.json para el simulador de la página.

Si la página de ARCA no se puede leer o no tiene el formato esperado, no toca nada.
Uso: python3 scripts/sincronizar_monotributo.py [--desde-archivo ARCHIVO]
"""
import html
import json
import os
import re
import sys
import urllib.request

URL = "https://www.afip.gob.ar/monotributo/categorias.asp"
DESTINO = os.path.join("herramientas", "monotributo.json")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

# data-title de cada celda (en minúsculas, sin acentos) -> clave en el JSON
COLUMNAS = [
    ("ingresos brutos", "ingresos"),
    ("superficie", "superficie"),
    ("energia", "energia"),
    ("alquileres", "alquileres"),
    ("precio unitario", "precio_unitario"),
    ("impuesto integrado: locaciones", "imp_servicios"),
    ("impuesto integrado: venta", "imp_bienes"),
    ("aportes al sipa", "sipa"),
    ("aportes obra", "obra_social"),
    ("total: locaciones", "total_servicios"),
    ("total: venta", "total_bienes"),
]


def sin_acentos(t):
    return t.lower().translate(str.maketrans("áéíóúÁÉÍÓÚ", "aeiouaeiou"))


def numero(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    m = re.search(r"[\d.]+(,\d+)?", t.replace(" ", ""))
    if not m:
        raise ValueError(f"sin número: {t!r}")
    return float(m.group(0).replace(".", "").replace(",", "."))


def leer(texto):
    texto = re.sub(r"(?s)<!--.*?-->", "", texto)
    vig = re.search(r"Valores de aplicaci[oó]n desde el ([\d/]+)", texto)
    if not vig:
        raise ValueError("no encontré la fecha de vigencia")
    categorias = []
    for fila in re.findall(r"(?s)<tr>(.*?)</tr>", texto):
        cat = re.search(r'<th[^>]*scope="row"[^>]*>\s*([A-K])\s*</th>', fila)
        if not cat:
            continue
        datos = {"categoria": cat.group(1)}
        for titulo, valor in re.findall(r'(?s)<td[^>]*data-title="([^"]+)"[^>]*>(.*?)</td>', fila):
            t = sin_acentos(html.unescape(titulo))
            for clave_titulo, clave in COLUMNAS:
                if t.startswith(clave_titulo) and clave not in datos:
                    datos[clave] = numero(valor)
                    break
        categorias.append(datos)
    claves = [c for _, c in COLUMNAS]
    if [c["categoria"] for c in categorias] != list("ABCDEFGHIJK"):
        raise ValueError("las categorías no son A a K")
    for c in categorias:
        falta = [k for k in claves if k not in c]
        if falta:
            raise ValueError(f"categoría {c['categoria']}: faltan {falta}")
    return {"vigencia": vig.group(1), "fuente": URL, "categorias": categorias}


def main():
    if "--desde-archivo" in sys.argv:
        texto = open(sys.argv[sys.argv.index("--desde-archivo") + 1], encoding="utf-8", errors="replace").read()
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": UA})
        texto = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
    try:
        datos = leer(texto)
    except ValueError as e:
        sys.exit(f"No pude leer el cuadro de ARCA ({e}); no toco nada.")
    os.makedirs(os.path.dirname(DESTINO), exist_ok=True)
    nuevo = json.dumps(datos, ensure_ascii=False, indent=1) + "\n"
    anterior = open(DESTINO, encoding="utf-8").read() if os.path.exists(DESTINO) else ""
    if nuevo != anterior:
        open(DESTINO, "w", encoding="utf-8").write(nuevo)
        print(f"Monotributo actualizado: valores desde el {datos['vigencia']}")
    else:
        print("Monotributo sin cambios.")


if __name__ == "__main__":
    main()
