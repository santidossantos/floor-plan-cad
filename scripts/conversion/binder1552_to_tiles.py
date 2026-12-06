"""Pasa 20 láminas de Binder1552.pdf a tiles de 1024 px.

Cada lámina se rasteriza a 1 cm por píxel, como FloorPlanCAD en 1024 px:
dpi = 2.54 × escala. Los tiles del borde se completan con blanco y los tiles
en blanco se descartan.
"""

import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

# Una lámina A0 a 1 cm por píxel supera el límite de píxeles de PIL
Image.MAX_IMAGE_PIXELS = None

TILE = 1024
CM_PER_INCH = 2.54
# Un tile sin ningún píxel más oscuro que esto está en blanco; 200 conserva las líneas gris claro
INK = 200

# Página del PDF -> escala (1:N). Láminas con mobiliario; la p1 es la única con camas dibujadas.
# La escala sale del rótulo o, si falta o no coincide, de la puerta más común tomada como de 0.8 m.
SHEETS = {
    1: 200,                                     # Borda, sala 14 con camas
    76: 100, 85: 100,                           # Quemados, 1° piso y planta baja
    123: 247, 135: 250, 178: 268,               # Muñiz
    666: 67, 669: 72, 674: 45, 676: 46,         # Elizalde
    799: 73, 800: 89,                           # Vélez Sarsfield
    920: 200,                                   # Ramos Mejía, consultas externas
    1277: 200, 1279: 200,                       # Edificio nuevo (plano IN-HS)
    1461: 83, 1462: 195, 1464: 169, 1467: 250, 1469: 124,  # Pirovano
}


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
    parser = argparse.ArgumentParser(description="Convert 20 Binder1552 sheets to 1024 px tiles")
    parser.add_argument("--pdf", required=True, help="Path to Binder1552.pdf")
    parser.add_argument("--output", required=True, help="Output folder for the tiles")
    args = parser.parse_args()

    output = Path(args.output)
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        for page, scale in SHEETS.items():
            image = render(args.pdf, page, CM_PER_INCH * scale, folder)
            count = blank = 0
            for row, col, tile in tiles(image):
                if not (tile < INK).any():
                    blank += 1
                    continue
                Image.fromarray(tile).save(output / f"p{page:04d}_{row:02d}_{col:02d}.png")
                count += 1
            print(f"p{page}: {image.shape[1]} x {image.shape[0]} px, {count} tiles, {blank} en blanco descartados")


if __name__ == "__main__":
    main()
