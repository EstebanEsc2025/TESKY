#!/usr/bin/env python3
"""Reúne los colores investigados de cada modelo y normaliza sus fotos.

Lee data/investigacion/colores-*.json y las fotos de data/imagenes/colores/, aplica las exclusiones de
data/ajustes.json ("colores_fuera") y escribe:
  data/colores.json                         {handle: [{nombre, hex, imagen}]}
  data/imagenes/c/<handle>--<slug>.jpg      lienzo blanco de 1200 px, igual que la foto principal
No se usan fotos con marca de agua (GSMArena). Uso: python3 scripts/catalogo/colores.py
"""
import glob, json, os, re, sys, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from imagenes import normalizar

RAIZ = os.path.join(os.path.dirname(__file__), "..", "..")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def main():
    aj = json.load(open(os.path.join(RAIZ, "data", "ajustes.json")))
    fuera = {k: v for k, v in aj.get("colores_fuera", {}).items() if isinstance(v, list)}
    out = os.path.join(RAIZ, "data", "imagenes", "c"); os.makedirs(out, exist_ok=True)
    res, nimg, sin_img, malas = {}, 0, 0, []
    for f in sorted(glob.glob(os.path.join(RAIZ, "data", "investigacion", "colores-*.json"))):
        for p in json.load(open(f)):
            L, vistos = [], set()
            for c in p.get("colores") or []:
                nombre = re.sub(r"\s+", " ", c["nombre"]).strip()
                nombre = nombre[0].upper() + nombre[1:]
                if nombre in fuera.get(p["handle"], []) or nombre.lower() in vistos:
                    continue
                vistos.add(nombre.lower())
                hexa = c.get("hex") if re.fullmatch(r"#[0-9a-fA-F]{6}", c.get("hex") or "") else None
                im, archivo = c.get("imagen"), None
                if im and "gsmarena" not in (im.get("url") or "").lower():
                    src = os.path.join(RAIZ, im["archivo"])
                    if os.path.exists(src):
                        nom = f"{p['handle']}--{slug(nombre)}.jpg"
                        try:
                            normalizar(src, os.path.join(out, nom)); archivo = nom; nimg += 1
                        except Exception as e:
                            malas.append(f"{src}: {e}")
                if not archivo: sin_img += 1
                L.append(dict(nombre=nombre, hex=hexa, imagen=archivo))
            res[p["handle"]] = L[:6]
    json.dump(res, open(os.path.join(RAIZ, "data", "colores.json"), "w"), ensure_ascii=False, indent=1)
    print(len(res), "productos,", sum(len(v) for v in res.values()), "colores,", nimg, "fotos,", sin_img, "colores sin foto")
    print("sin colores:", [h for h, v in res.items() if not v]); print("fotos con error:", malas)

if __name__ == "__main__":
    main()
