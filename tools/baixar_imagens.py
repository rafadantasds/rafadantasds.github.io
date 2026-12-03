#!/usr/bin/env python3
"""Baixa as imagens do Figma e salva em assets/img como .webp.

Uso: python3 tools/baixar_imagens.py urls.json
urls.json = {"<nome>": "<url temporária do Figma>", ...}
  <nome> é o começo do imageHash (8 letras, ex.: "7d44574b") para as imagens
  originais, ou o nome do export (ex.: "tokki-logo"), como em figma-images.json.
Precisa de: pip install pillow
"""
import json, os, sys, io, urllib.request
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, "assets", "img")
MAX_W = 2000  # largura máxima: bom em telas retina sem pesar demais

def main(arq):
    os.makedirs(DEST, exist_ok=True)
    urls = json.load(open(arq))
    falhas = []
    for nome, url in urls.items():
        try:
            dados = urllib.request.urlopen(url, timeout=60).read()
            im = Image.open(io.BytesIO(dados))
            im = im.convert("RGBA") if im.mode in ("RGBA", "LA", "P") else im.convert("RGB")
            if im.width > MAX_W:
                im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
            saida = os.path.join(DEST, f"{nome}.webp")
            im.save(saida, "WEBP", quality=82, method=6)
            print(f"ok  {nome}.webp  {im.width}x{im.height}  {os.path.getsize(saida)//1024} KB")
        except Exception as ex:
            falhas.append(nome); print("ERRO", nome, ex)
    # og.jpg para compartilhamento (capa do Tokki)
    capa = os.path.join(DEST, "7d44574b.webp")
    if os.path.exists(capa):
        im = Image.open(capa).convert("RGB"); im.thumbnail((1200, 1200)); im.save(os.path.join(DEST, "og.jpg"), quality=85)
    print("falhas:", falhas or "nenhuma")

if __name__ == "__main__":
    main(sys.argv[1])
