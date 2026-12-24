#!/usr/bin/env python3
"""Parte data/productos.jsonl en lotes compactos de productSet para cargarlos por la API normal.

Uso: python3 scripts/catalogo/lotes.py <carpeta-de-salida> [--solo handle ...] [--max-bytes N]
Cada lote NN.graphql trae varios productSet con alias p0..pN y sus variables en NN.vars.json
(colecciones y direcciones de las fotos, para no repetirlas en cada variante).
"""
import json, os, sys, glob

def main():
    args = sys.argv[1:]; out = args.pop(0); solo, tope = set(), 16000
    while args:
        a = args.pop(0)
        if a == "--solo":
            while args and not args[0].startswith("--"): solo.add(args.pop(0))
        elif a == "--max-bytes": tope = int(args.pop(0))
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, "[0-9][0-9].*")):
        os.remove(f)
    raiz = os.path.join(os.path.dirname(__file__), "..", "..")
    L = [json.loads(l) for l in open(os.path.join(raiz, "data", "productos.jsonl"))]
    if solo: L = [x for x in L if x["identifier"]["handle"] in solo]
    q = lambda s: json.dumps(s, ensure_ascii=False)
    def prod(i, x, V):
        """V: dict valor -> nombre de variable (se va llenando)."""
        def var(val, tipo):
            k = (val, tipo)
            if k not in V: V[k] = f"$v{len(V)}"
            return V[k]
        n = x["input"]
        mf = ",".join(f'{{namespace:"tesky",key:{q(m["key"])},type:{q(m["type"])},value:{q(m["value"])}}}' for m in n["metafields"])
        opts = ",".join('{name:%s,values:[%s]}' % (q(o["name"]), ",".join(f'{{name:{q(v["name"])}}}' for v in o["values"])) for o in n["productOptions"])
        def vv(v):
            ov = ",".join(f'{{optionName:{q(o["optionName"])},name:{q(o["name"])}}}' for o in v["optionValues"])
            s = f'{{optionValues:[{ov}],price:{q(v["price"])}'
            # Siempre explícito: sin esto, Shopify le copia a una variante nueva el precio de referencia de la anterior.
            s += ",compareAtPrice:" + (q(v["compareAtPrice"]) if "compareAtPrice" in v else "null")
            s += ",inventoryPolicy:CONTINUE"
            if "file" in v: s += f',file:{{originalSource:{var(v["file"]["originalSource"], "String!")},contentType:IMAGE}}'
            return s + "}"
        vs = ",".join(vv(v) for v in n["variants"])
        cols = ",".join(var(c, "ID!") for c in n["collections"])
        tags = ",".join(q(t) for t in n["tags"])
        files = ",".join(f'{{originalSource:{var(f["originalSource"], "String!")},alt:{q(f["alt"])},contentType:IMAGE}}' for f in n.get("files", []))
        return (f'p{i}:productSet(identifier:{{handle:{q(n["handle"])}}},input:{{title:{q(n["title"])},handle:{q(n["handle"])},vendor:{q(n["vendor"])},'
                f'productType:{q(n["productType"])},status:ACTIVE,tags:[{tags}],descriptionHtml:{q(n["descriptionHtml"])},metafields:[{mf}],collections:[{cols}],'
                f'productOptions:[{opts}],variants:[{vs}],files:[{files}]}}){{product{{id}} userErrors{{field message}}}}')
    lotes, cur, V = [], [], {}
    def cerrar():
        nonlocal cur, V
        if cur:
            doc = "mutation(" + ",".join(f"{n}:{t}" for (val, t), n in V.items()) + "){\n" + "\n".join(cur) + "\n}"
            lotes.append((doc, {n[1:]: val for (val, t), n in V.items()}, len(cur)))
        cur, V = [], {}
    for x in L:
        V2 = dict(V); linea = prod(len(cur), x, V2)
        if cur and sum(len(c) for c in cur) + len(linea) > tope:
            cerrar(); V2 = {}; linea = prod(0, x, V2)
        cur.append(linea); V = V2
    cerrar()
    tot = 0
    for k, (doc, vars_, n) in enumerate(lotes, 1):
        open(os.path.join(out, f"{k:02d}.graphql"), "w").write(doc)
        json.dump(vars_, open(os.path.join(out, f"{k:02d}.vars.json"), "w"), ensure_ascii=False)
        tot += len(doc) + len(json.dumps(vars_))
    print(len(L), "productos en", len(lotes), "lotes,", tot, "bytes; productos por lote:", [n for _, _, n in lotes])

if __name__ == "__main__":
    main()
