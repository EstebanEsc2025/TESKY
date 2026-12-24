#!/usr/bin/env python3
"""Parte data/productos.jsonl en lotes compactos de productSet para cargarlos por la API normal.

Uso: python3 scripts/catalogo/lotes.py <carpeta-de-salida> [handle-a-omitir ...]
Cada lote NN.graphql trae hasta 8 productSet con alias p0..p7 y sus variables en NN.vars.json.
"""
import json, os, sys, glob

def main():
    out = sys.argv[1]; omitir = set(sys.argv[2:])
    os.makedirs(out, exist_ok=True)
    for f in glob.glob(os.path.join(out, "[0-9][0-9].*")):
        os.remove(f)
    raiz = os.path.join(os.path.dirname(__file__), "..", "..")
    L = [json.loads(l) for l in open(os.path.join(raiz, "data", "productos.jsonl"))]
    L = [x for x in L if x["identifier"]["handle"] not in omitir]
    q = lambda s: json.dumps(s, ensure_ascii=False)
    ids = sorted({c for x in L for c in x["input"]["collections"]})
    C = {c: f"$c{i+1}" for i, c in enumerate(ids)}
    def prod(i, x):
        n = x["input"]
        mf = ",".join(f'{{namespace:$n,key:{q(m["key"])},type:$t,value:{q(m["value"])}}}' for m in n["metafields"])
        opts = ",".join(f'{{name:{q(v["name"])}}}' for v in n["productOptions"][0]["values"])
        vs = ",".join('{optionValues:[{optionName:"Memoria",name:%s}],price:%s%s,inventoryPolicy:CONTINUE}' % (
            q(v["optionValues"][0]["name"]), q(v["price"]), (",compareAtPrice:" + q(v["compareAtPrice"])) if "compareAtPrice" in v else "") for v in n["variants"])
        cols = ",".join(C[c] for c in n["collections"])
        tags = ",".join(q(t) for t in n["tags"])
        img = f'files:[{{originalSource:{q(n["files"][0]["originalSource"])},contentType:IMAGE}}]' if n.get("files") else "files:[]"
        return (f'p{i}:productSet(identifier:{{handle:{q(n["handle"])}}},input:{{title:{q(n["title"])},handle:{q(n["handle"])},vendor:{q(n["vendor"])},'
                f'productType:{q(n["productType"])},status:ACTIVE,tags:[{tags}],descriptionHtml:{q(n["descriptionHtml"])},metafields:[{mf}],collections:[{cols}],'
                f'productOptions:[{{name:"Memoria",values:[{opts}]}}],variants:[{vs}],{img}}}){{product{{id}} userErrors{{field message}}}}')
    N = 8; tot = 0
    for b in range(0, len(L), N):
        body = "\n".join(prod(i, x) for i, x in enumerate(L[b:b+N]))
        used = [v for v in C.values() if v + "," in body or v + "]" in body]
        doc = "mutation($n:String!,$t:String!," + ",".join(v + ":ID!" for v in used) + "){\n" + body + "\n}"
        k = b // N + 1
        open(os.path.join(out, f"{k:02d}.graphql"), "w").write(doc); tot += len(doc)
        vars_ = {"n": "tesky", "t": "single_line_text_field"}
        vars_.update({v[1:]: c for c, v in C.items() if v in used})
        json.dump(vars_, open(os.path.join(out, f"{k:02d}.vars.json"), "w"))
    print(len(L), "productos en", (len(L) + N - 1) // N, "lotes,", tot, "bytes")

if __name__ == "__main__":
    main()
