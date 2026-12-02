#!/usr/bin/env python3
"""Sincroniza la calculadora de intereses con la de ARCA.

Baja de serviciosweb.afip.gob.ar/genericos/calculoInteres los mismos archivos
que usa la calculadora oficial (funciones de cálculo y tablas de tasas) y los
guarda sin modificar en calculadora/arca/. Así la calculadora de la página usa
exactamente el mismo código y las mismas tasas que ARCA.

Si algo no se puede bajar o no tiene el formato esperado, no toca nada.
Uso: python3 scripts/sincronizar_calculadora.py [--desde-carpeta DIR]
"""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timedelta, timezone

BASE = "https://serviciosweb.afip.gob.ar/genericos/calculoInteres/"
DESTINO = os.path.join("calculadora", "arca")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

JS = {
    "funciones.js": "js/funciones.js",
    "funciones_resar.js": "js/funciones_resar.js",
    "funciones_puni.js": "js/funciones_puni.js",
}
PAGINAS = {
    "resar": "resarcitorios.aspx",
    "puni": "punitorios.aspx",
    "comb": "combinado.aspx",
}


def bajar(ruta, carpeta=None):
    if carpeta:
        nombre = {"js/funciones.js": "j_funciones.js", "js/funciones_resar.js": "j_funciones_resar.js",
                  "js/funciones_puni.js": "j_funciones_puni.js"}.get(ruta, ruta)
        return open(os.path.join(carpeta, nombre), encoding="utf-8-sig").read()
    req = urllib.request.Request(BASE + ruta, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8-sig", "replace")


def script_tasas(html):
    for m in re.finditer(r"(?s)<script type=\"text/javascript\">(.*?)</script>", html):
        cuerpo = m.group(1)
        if "var fecha = new Array()" in cuerpo and "tasa[1]" in cuerpo:
            return cuerpo.strip() + "\n"
    raise ValueError("no encontré el script de tasas")


def tabla_evolucion(html):
    i = html.find('id="tasasEvolucion"')
    if i < 0:
        raise ValueError("no encontré la tabla de evolución de tasas")
    resto = html[i:]
    t = resto[resto.find("<table"):]
    t = t[:t.find("</table>") + len("</table>")]
    if "Resarcitorios" not in t or "Punitorios" not in t:
        raise ValueError("la tabla de evolución no tiene el formato esperado")
    return t + "\n"


def ultima_tasa(script):
    pares = re.findall(r"fecha\[(\d+)\] = '([\d/]+)'; tasa\[\1\] = ([\d.]+);", script)
    return pares[-1][1], float(pares[-1][2])


def main():
    carpeta = None
    if "--desde-carpeta" in sys.argv:
        carpeta = sys.argv[sys.argv.index("--desde-carpeta") + 1]

    archivos = {}
    for nombre, ruta in JS.items():
        codigo = bajar(ruta, carpeta)
        if "function calc(" not in codigo or "function validar(" not in codigo:
            sys.exit(f"{nombre}: no tiene el formato esperado; no toco nada")
        archivos[nombre] = codigo

    paginas = {k: bajar(v, carpeta) for k, v in PAGINAS.items()}
    for k, html in paginas.items():
        archivos[f"tasas_{k}.js"] = script_tasas(html)
    archivos["evolucion.html"] = tabla_evolucion(paginas["puni"])

    if "tasas(tipo)" not in archivos["tasas_comb.js"]:
        sys.exit("tasas_comb.js no tiene la función tasas(tipo); no toco nada")

    desde_r, tasa_r = ultima_tasa(archivos["tasas_resar.js"])
    desde_p, tasa_p = ultima_tasa(archivos["tasas_puni.js"])

    os.makedirs(DESTINO, exist_ok=True)
    cambios = []
    for nombre, contenido in archivos.items():
        ruta = os.path.join(DESTINO, nombre)
        anterior = open(ruta, encoding="utf-8", newline="").read() if os.path.exists(ruta) else None
        if anterior != contenido:
            with open(ruta, "w", encoding="utf-8", newline="") as f:
                f.write(contenido)
            cambios.append(nombre)

    info_ruta = os.path.join(DESTINO, "info.json")
    info = {"resarcitorios": {"desde": desde_r, "tasa_mensual": tasa_r},
            "punitorios": {"desde": desde_p, "tasa_mensual": tasa_p}}
    anterior = json.load(open(info_ruta)) if os.path.exists(info_ruta) else {}
    if cambios or {k: anterior.get(k) for k in info} != info:
        info["sincronizado"] = datetime.now(timezone(timedelta(hours=-3))).strftime("%d/%m/%Y")
        json.dump(info, open(info_ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        cambios.append("info.json")

    print("Cambios:", ", ".join(cambios) if cambios else "ninguno")
    print(f"Tasa vigente: resarcitorios {tasa_r}% mensual desde {desde_r}; punitorios {tasa_p}% desde {desde_p}")


if __name__ == "__main__":
    main()
