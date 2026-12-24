#!/usr/bin/env python3
"""Compara lo publicado en la tienda con data/productos.json.

Lee el catálogo público de la tienda (products.json) y revisa, producto por producto:
título, marca, tipo, etiquetas, variantes (color y memoria), precio, precio de referencia e imagen.
Uso: python3 scripts/catalogo/verificar.py [https://dominio]
"""
import json, os, sys, urllib.request

def main():
    base = sys.argv[1] if len(sys.argv) > 1 else "https://teskycell.com"
    raiz = os.path.join(os.path.dirname(__file__), "..", "..")
    esperado = {p["handle"]: p for p in json.load(open(os.path.join(raiz, "data", "productos.json")))}
    vivos, pag = {}, 1
    while True:
        req = urllib.request.Request(f"{base}/products.json?limit=250&page={pag}", headers={"User-Agent": "Mozilla/5.0"})
        d = json.load(urllib.request.urlopen(req, timeout=60))["products"]
        if not d: break
        for p in d: vivos[p["handle"]] = p
        pag += 1
    errores, ok = [], 0
    for h, e in esperado.items():
        v = vivos.get(h)
        if not v:
            errores.append(f"{h}: no está publicado"); continue
        mal = []
        if v["title"] != e["titulo"]: mal.append(f"título '{v['title']}'")
        if v["vendor"] != e["vendor"]: mal.append(f"marca '{v['vendor']}'")
        if v["product_type"] != e["tipo"]: mal.append(f"tipo '{v['product_type']}'")
        if sorted(v["tags"]) != sorted(e["tags"]): mal.append(f"etiquetas {v['tags']}")
        if not v["images"]: mal.append("sin imagen")
        cs = [c["nombre"] for c in e.get("colores") or []]
        ev = {(f"{c} / " if c else "") + x["etiqueta"]: x for c in (cs or [None]) for x in e["variantes"]}
        sin_foto = [x["title"] for x in v["variants"] if cs and not x.get("featured_image") and any(c["nombre"] == x["title"].split(" / ")[0] and c["imagen"] for c in e["colores"])]
        if sin_foto: mal.append(f"variantes sin foto de color: {sin_foto[:3]}")
        vv = {x["title"]: x for x in v["variants"]}
        if set(ev) != set(vv): mal.append(f"variantes {sorted(vv)} en vez de {sorted(ev)}")
        for k in set(ev) & set(vv):
            if int(float(vv[k]["price"])) != ev[k]["web"]: mal.append(f"{k}: precio {vv[k]['price']} en vez de {ev[k]['web']}")
            c = vv[k].get("compare_at_price"); c = int(float(c)) if c else None
            if c != ev[k]["ref"]: mal.append(f"{k}: referencia {c} en vez de {ev[k]['ref']}")
        if mal: errores.append(f"{h}: " + "; ".join(mal))
        else: ok += 1
    sobran = sorted(set(vivos) - set(esperado))
    print(f"publicados {len(vivos)} | esperados {len(esperado)} | correctos {ok} | con diferencias {len(errores)}")
    for x in errores: print(" -", x)
    print("publicados que no están en el catálogo:", sobran)

if __name__ == "__main__":
    main()
