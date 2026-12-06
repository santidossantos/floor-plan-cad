"""Pasa las láminas elegidas de Binder1552.pdf a tiles de 1024 px.

Cada lámina se rasteriza a 1 cm por píxel, como FloorPlanCAD en 1024 px:
dpi = 2.54 × escala, con la escala de la lámina en --pages. Los tiles del
borde se completan con blanco.
"""

import argparse
import csv
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

# Una lámina A0 a 1 cm por píxel supera el límite de píxeles de PIL
Image.MAX_IMAGE_PIXELS = None

TILE = 1024
CM_PER_INCH = 2.54


def render(pdf, page, dpi, folder):
    """Lámina en escala de grises, rasterizada desde el vector con pdftoppm (poppler)."""
    out = Path(folder) / "page"
    # stderr se descarta: el PDF repite avisos de fuentes que no afectan el dibujo
    subprocess.run(["pdftoppm", "-gray", "-r", f"{dpi:.2f}", "-f", str(page), "-l", str(page),
                    "-singlefile", str(pdf), str(out)], check=True, stderr=subprocess.DEVNULL)
    return np.asarray(Image.open(out.with_suffix(".pgm")))


def tiles(image):
    """Cortes de TILE × TILE, con su fila y columna."""
    h, w = image.shape
    for row, y in enumerate(range(0, h, TILE)):
        for col, x in enumerate(range(0, w, TILE)):
            tile = np.full((TILE, TILE), 255, np.uint8)
            crop = image[y:y + TILE, x:x + TILE]
            tile[:crop.shape[0], :crop.shape[1]] = crop
            yield row, col, tile


def main():
    parser = argparse.ArgumentParser(description="Convert the selected Binder1552 sheets to 1024 px tiles")
    parser.add_argument("--pdf", required=True, help="Path to Binder1552.pdf")
    parser.add_argument("--pages", required=True, help="CSV with the columns pagina and escala")
    parser.add_argument("--output", required=True, help="Output folder for the tiles")
    args = parser.parse_args()

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    with open(args.pages, newline="") as f:
        sheets = list(csv.DictReader(f))

    with tempfile.TemporaryDirectory() as folder:
        for sheet in sheets:
            page = int(sheet["pagina"])
            image = render(args.pdf, page, CM_PER_INCH * int(sheet["escala"]), folder)
            count = 0
            for row, col, tile in tiles(image):
                Image.fromarray(tile).save(output / f"p{page:04d}_{row:02d}_{col:02d}.png")
                count += 1
            print(f"p{page}: {image.shape[1]} x {image.shape[0]} px, {count} tiles")


if __name__ == "__main__":
    main()
