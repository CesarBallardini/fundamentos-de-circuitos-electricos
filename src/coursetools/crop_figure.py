"""Recorta una región de una página del PDF como PNG (para figuras que la detección automática no separó bien).

Uso: python -m coursetools.crop_figure <pdf> <página PDF, 1 = primera> <x0> <y0> <x1> <y1> <salida.png> [ppp]
Las coordenadas van en puntos PDF. En las imágenes de book/work/<clave>/pages (150 ppp),
puntos = píxeles × 72 / 150. La resolución es 200 ppp salvo que se indique otra (400 para leer ecuaciones).
"""

import sys

import pymupdf


def main(pdf: str, page: str, x0: str, y0: str, x1: str, y1: str, out: str, dpi: str = '200') -> None:
    """Recorta el rectángulo (en puntos PDF) de la página indicada y lo guarda como PNG (200 ppp por omisión)."""
    doc = pymupdf.open(pdf)
    rect = pymupdf.Rect(float(x0), float(y0), float(x1), float(y1)) & doc[int(page) - 1].rect
    doc[int(page) - 1].get_pixmap(dpi=int(dpi), clip=rect).save(out)
    print(f'{out}: {rect}')


if __name__ == '__main__':
    main(*sys.argv[1:])
