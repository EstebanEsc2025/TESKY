#!/usr/bin/env python3
"""Arma el catálogo final de Tesky a partir de la lista de la tienda y la investigación.

Entradas: data/catalogo.json (lista de la asesora) y data/investigacion/<marca>.json.
Salidas:  data/productos.json (legible), data/productos.jsonl (carga masiva de Shopify)
          y docs/catalogo/precios.md (tabla de precios con la fuente de cada precio de referencia).

Reglas de precio (cambiar aquí y volver a ejecutar):
- Precio web = precio de la tienda + envío incluido (flete base + seguro sobre el valor).
- Precio de referencia = el menor precio que hoy paga un comprador en otra tienda, según la investigación.
  Solo se usa si supera al precio web en al menos AHORRO_MIN. Nunca se inventa.
Uso: python3 scripts/catalogo/construir.py <sha-del-commit-con-las-imágenes>
"""
import json, os, re, sys, glob, math

RAIZ = os.path.join(os.path.dirname(__file__), "..", "..")
FLETE_BASE = 15000        # flete nacional estimado para un paquete pequeño
SEGURO = 0.01             # seguro sobre el valor declarado
REDONDEO = 5000           # el envío se redondea hacia arriba a este múltiplo
AHORRO_MIN = 0.03         # el precio de referencia debe superar al web al menos en esto
AHORRO_MAX = 0.40         # por encima de esto la referencia se descarta por sospechosa y se revisa a mano
FECHA_REF = "24 de diciembre de 2026"
COL = {"celulares": "gid://shopify/Collection/531690651877", "ofertas": "gid://shopify/Collection/531690815717",
       "mas-vendidos": "gid://shopify/Collection/531690848485"}

def envio(precio):
    return int(math.ceil((FLETE_BASE + precio * SEGURO) / REDONDEO) * REDONDEO)

def etiqueta(v):
    v = v.strip()
    m = re.match(r"^(5G )?(\d+)/(\d+) GB$", v)
    if m:
        return ("5G · " if m.group(1) else "") + f"{m.group(2)} GB RAM · {m.group(3)} GB"
    if v == "256 GB solo SIM":
        return "256 GB · solo SIM física"
    return v

MAL = re.compile(r"(^|\. )agotado( en| hoy|:|\.|$)|producto agotado|combo|vendedor externo|tercero|marketplace|no es pagable|sin stock", re.I)

def sirve(x):
    """Una referencia sirve si es un precio que hoy se puede pagar por el equipo solo, en una tienda propia."""
    return isinstance(x.get("precio"), (int, float)) and x["precio"] > 0 and not MAL.search((x.get("nota") or "") + " " + (x.get("tienda") or "").replace("Mercado Libre (", "ML ("))

def pesos(n):
    return "$" + f"{n:,}".replace(",", ".")

def main():
    sha = sys.argv[1] if len(sys.argv) > 1 else "HEAD"
    cat = json.load(open(os.path.join(RAIZ, "data", "catalogo.json")))
    inv = {}
    for f in glob.glob(os.path.join(RAIZ, "data", "investigacion", "*.json")):
        if os.path.basename(f) == "grupos.json" or os.path.basename(f).startswith("colores-"):
            continue
        for o in json.load(open(f)):
            inv[o["handle"]] = o
    aj = json.load(open(os.path.join(RAIZ, "data", "ajustes.json")))
    extra = {}
    fx = os.path.join(RAIZ, "data", "colecciones.json")
    if os.path.exists(fx):
        extra = json.load(open(fx))
    colores = {}
    fc = os.path.join(RAIZ, "data", "colores.json")
    if os.path.exists(fc):
        colores = json.load(open(fc))
    productos, filas, pend, caros = [], [], [], []
    for p in cat:
        r = inv.get(p["handle"], {})
        sp = (r.get("specs") or {}) if r.get("encontrado", True) else {}
        exhib = p["estado"] == "exhibicion"
        titulo = aj["titulos"].get(p["handle"], p["titulo"].replace("Xiaomi Poco", "POCO"))
        etq = lambda v: aj["etiquetas"].get(p["handle"], {}).get(v, etiqueta(v))
        vendor = p["marca"]
        refs = {}
        for x in (r.get("referencias_precio") or []):
            if sirve(x):
                refs.setdefault(x["variante"], []).append(x)
        variantes, tiendas = [], set()
        for v in p["variantes"]:
            if not v["precio_tienda"]:
                pend.append(f"{titulo} {v['variante']}: sin precio claro en la lista"); continue
            web = v["precio_tienda"] + envio(v["precio_tienda"])
            comp, fuente = None, None
            cand = refs.get(v["variante"], [])
            if cand and not exhib:
                m = min(cand, key=lambda x: x["precio"])
                if (m["precio"] - web) / m["precio"] > AHORRO_MAX:
                    pend.append(f"{titulo} {etq(v['variante'])}: referencia sospechosa descartada ({m['tienda']} {pesos(int(m['precio']))} frente a {pesos(web)})")
                elif m["precio"] >= web * (1 + AHORRO_MIN):
                    comp, fuente = int(m["precio"]), m
                    tiendas.add(re.sub(r"\s*\(.*?\)", "", m["tienda"]).strip())
                elif m["precio"] < web:
                    caros.append((titulo, etq(v["variante"]), web, int(m["precio"]), m["tienda"], m["url"]))
            variantes.append(dict(etiqueta=etq(v["variante"]), tienda=v["precio_tienda"], envio=envio(v["precio_tienda"]), web=web, ref=comp, fuente=fuente, duda=v.get("duda")))
            filas.append((titulo, etq(v["variante"]), v["precio_tienda"], envio(v["precio_tienda"]), web, comp, fuente, v.get("duda")))
        if not variantes:
            continue
        img = os.path.join(RAIZ, "data", "imagenes", "web", p["handle"] + ".jpg")
        tiene_img = os.path.exists(img)
        if not tiene_img:
            pend.append(f"{titulo}: sin imagen")
        desc = r.get("descripcion") or ""
        html = ""
        if exhib:
            html += "<p><strong>Equipo de exhibición:</strong> no es nuevo ni viene sellado. Pregúntanos por su estado antes de comprar.</p>"
        if desc:
            html += f"<p>{desc}</p>"
        mf = []
        def add(k, val, tipo="single_line_text_field"):
            if val:
                mf.append(dict(namespace="tesky", key=k, type=tipo, value=str(val)))
        add("pantalla", sp.get("pantalla")); add("bateria", sp.get("bateria")); add("camara", sp.get("camara")); add("red", sp.get("red"))
        if len(variantes) == 1:
            m = re.match(r"^(?:5G · )?(\d+ GB) RAM · (\d+ GB)$", variantes[0]["etiqueta"])
            if m:
                add("ram", m.group(1)); add("memoria", m.group(2))
        cs = colores.get(p["handle"], [])
        if cs:
            add("colores", json.dumps({c["nombre"]: c["hex"] for c in cs if c["hex"]}, ensure_ascii=False), "json")
        if tiendas:
            add("referencia_precio", f"Precio en otras tiendas consultado el {FECHA_REF} ({', '.join(sorted(tiendas))}).")
        tags = [re.sub(r"[^a-z0-9]+", "-", vendor.lower())]
        if exhib: tags.append("exhibicion")
        if (sp.get("red") or "").upper().startswith("5G"): tags.append("5g")
        if p["tipo"] == "Tablet": tags.append("tablet")
        cols = [COL["celulares"]]
        if any(v["ref"] for v in variantes): cols.append(COL["ofertas"])
        if exhib and extra.get("iphone-de-exhibicion"): cols.append(extra["iphone-de-exhibicion"])
        if vendor == "Apple" and not exhib and extra.get("iphone"): cols.append(extra["iphone"])
        ahorro = max([(v["ref"] - v["web"]) / v["ref"] for v in variantes if v["ref"]] or [0])
        productos.append(dict(handle=p["handle"], titulo=titulo, vendor=vendor, tipo=p["tipo"], exhib=exhib, tags=tags, html=html, metafields=mf,
                              variantes=variantes, colores=cs, imagen=tiene_img, colecciones=cols, ahorro=round(ahorro, 4), encontrado=bool(r.get("encontrado", False))))
    # Recomendaciones de la semana: variadas por marca, con Apple primero. De cada marca, los de mayor
    # ahorro verificado frente a otras tiendas (2 de Apple, 2 de Samsung, 1 de cada una de las demás).
    cupo = [("Apple", 2), ("Samsung", 2), ("Xiaomi", 1), ("Motorola", 1), ("Honor", 1), ("ZTE", 1)]
    top = []
    for marca, n in cupo:
        top += sorted([x for x in productos if x["vendor"] == marca and x["ahorro"] > 0 and x["imagen"] and not x["exhib"]], key=lambda x: -x["ahorro"])[:n]
    for x in top:
        x["colecciones"].append(COL["mas-vendidos"])
    base = f"https://raw.githubusercontent.com/EstebanEsc2025/TESKY/{sha}/data/imagenes/"
    with open(os.path.join(RAIZ, "data", "productos.jsonl"), "w") as f:
        for x in productos:
            cs = x["colores"]
            opciones, variantes, files = [], [], []
            if x["imagen"]:
                files.append(dict(originalSource=base + "web/" + x["handle"] + ".jpg", alt=x["titulo"], contentType="IMAGE"))
            for c in cs:
                if c["imagen"]:
                    files.append(dict(originalSource=base + "c/" + c["imagen"], alt=f"{x['titulo']} {c['nombre']}", contentType="IMAGE"))
            if cs:
                opciones.append(dict(name="Color", values=[dict(name=c["nombre"]) for c in cs]))
            opciones.append(dict(name="Memoria", values=[dict(name=v["etiqueta"]) for v in x["variantes"]]))
            for c in (cs or [None]):
                for v in x["variantes"]:
                    ov = ([dict(optionName="Color", name=c["nombre"])] if c else []) + [dict(optionName="Memoria", name=v["etiqueta"])]
                    var = dict(optionValues=ov, price=str(v["web"]), **({"compareAtPrice": str(v["ref"])} if v["ref"] else {}),
                               inventoryPolicy="CONTINUE", inventoryItem=dict(tracked=False, requiresShipping=True))
                    if c and c["imagen"]:
                        var["file"] = dict(originalSource=base + "c/" + c["imagen"], contentType="IMAGE")
                    variantes.append(var)
            inp = dict(title=x["titulo"], handle=x["handle"], vendor=x["vendor"], productType=x["tipo"], status="ACTIVE", tags=x["tags"],
                       descriptionHtml=x["html"], metafields=x["metafields"], collections=x["colecciones"],
                       productOptions=opciones, variants=variantes, files=files)
            f.write(json.dumps(dict(identifier=dict(handle=x["handle"]), input=inp), ensure_ascii=False) + "\n")
    json.dump(productos, open(os.path.join(RAIZ, "data", "productos.json"), "w"), ensure_ascii=False, indent=1)
    os.makedirs(os.path.join(RAIZ, "docs", "catalogo"), exist_ok=True)
    with open(os.path.join(RAIZ, "docs", "catalogo", "precios.md"), "w") as f:
        f.write(f"# Precios del catálogo\n\nGenerado por `scripts/catalogo/construir.py`. Envío incluido = flete base de {pesos(FLETE_BASE)} más seguro del {int(SEGURO*100)} % del valor, redondeado hacia arriba a {pesos(REDONDEO)}.\n\n")
        f.write("| Producto | Memoria | Precio tienda | Envío incluido | Precio web | Precio en otras tiendas | Fuente | Duda |\n|---|---|---|---|---|---|---|---|\n")
        for t, e, pt, en, w, c, fu, du in filas:
            fuente = f"[{fu['tienda']}]({fu['url']})" if fu else ""
            f.write(f"| {t} | {e} | {pesos(pt)} | {pesos(en)} | {pesos(w)} | {pesos(c) if c else ''} | {fuente} | {(du or '').replace('DUDA: ', '')} |\n")
        f.write("\n## Donde otra tienda vende más barato que Tesky\n\nNo se muestra ahorro en estos. Sirve para revisar el precio con el proveedor.\n\n| Producto | Memoria | Precio web Tesky | Precio en otra tienda | Tienda |\n|---|---|---|---|---|\n")
        for t, e, w, r_, ti, u in sorted(caros, key=lambda x: (x[3] - x[2]) / x[2]):
            f.write(f"| {t} | {e} | {pesos(w)} | {pesos(r_)} | [{ti}]({u}) |\n")
        f.write("\n## Dudas sobre la lista\n\n")
        for h, d in aj["dudas"].items():
            f.write(f"- **{h}**: {d}\n")
    nref = sum(1 for x in filas if x[5])
    print(len(productos), "productos,", len(filas), "variantes,", nref, "con precio de referencia,", sum(1 for x in productos if x["imagen"]), "con imagen")
    print("recomendaciones:", [(x["titulo"], f"{x['ahorro']*100:.0f}%") for x in top])
    print("más caro que otra tienda:", len(caros))
    print("pendientes:", pend)

if __name__ == "__main__":
    main()
