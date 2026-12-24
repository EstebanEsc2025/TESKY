#!/usr/bin/env python3
"""Normaliza las imágenes oficiales de producto para la tienda.

Lee data/imagenes/originales/<handle>.<ext> y escribe data/imagenes/web/<handle>.jpg:
lienzo cuadrado blanco de 1200 px, el equipo recortado a su contorno y centrado con margen.
No altera el equipo: solo recorta el fondo y lo centra.
Uso: python3 scripts/catalogo/imagenes.py
"""
import glob, os, sys
from PIL import Image, ImageChops

RAIZ = os.path.join(os.path.dirname(__file__), "..", "..", "data", "imagenes")
LADO, MARGEN = 1200, 0.11

def contorno(im):
    """Caja del equipo: por transparencia si la hay; si no, por diferencia con el color de la esquina."""
    if im.mode in ("RGBA", "LA") or "transparency" in im.info:
        a = im.convert("RGBA").split()[3]
        if a.getextrema()[0] < 250:
            return a.point(lambda v: 255 if v > 12 else 0).getbbox()
    rgb = im.convert("RGB")
    fondo = Image.new("RGB", rgb.size, rgb.getpixel((2, 2)))
    dif = ImageChops.difference(rgb, fondo).convert("L").point(lambda v: 255 if v > 14 else 0)
    return dif.getbbox()

def normalizar(src, dst):
    im = Image.open(src)
    caja = contorno(im) or (0, 0, im.width, im.height)
    rgba = im.convert("RGBA")
    blanco = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
    blanco.alpha_composite(rgba)
    rec = blanco.convert("RGB").crop(caja)
    util = int(LADO * (1 - 2 * MARGEN))
    f = min(util / rec.width, util / rec.height)
    rec = rec.resize((max(1, round(rec.width * f)), max(1, round(rec.height * f))), Image.LANCZOS)
    lienzo = Image.new("RGB", (LADO, LADO), (255, 255, 255))
    lienzo.paste(rec, ((LADO - rec.width) // 2, (LADO - rec.height) // 2))
    lienzo.save(dst, "JPEG", quality=88, optimize=True)
    return im.size, caja, f

def main():
    os.makedirs(os.path.join(RAIZ, "web"), exist_ok=True)
    n = 0
    for src in sorted(glob.glob(os.path.join(RAIZ, "originales", "*"))):
        h = os.path.splitext(os.path.basename(src))[0]
        try:
            tam, caja, f = normalizar(src, os.path.join(RAIZ, "web", h + ".jpg"))
            n += 1
            if f > 2.2:
                print(f"aviso: {h} se amplió {f:.1f} veces (original pequeño {tam})")
        except Exception as e:
            print("ERROR", h, e, file=sys.stderr)
    print(n, "imágenes normalizadas")

if __name__ == "__main__":
    main()
