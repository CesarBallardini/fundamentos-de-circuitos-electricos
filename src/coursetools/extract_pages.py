"""Etapa 1 de la conversión: prepara el material de cada capítulo para transcribirlo a Markdown.

Lee el PDF con las fuentes corregidas (src/coursetools/fix_pdf_unicode.py) y, por cada capítulo o apéndice del índice
del PDF, escribe en <carpeta de trabajo>/<clave>/ (book/work/<clave>/):

- pages/pNNNN.png: la página renderizada, para leer ecuaciones y diagramas;
- pages/pNNNN.txt: el texto de la página, en orden de lectura aproximado;
- manifest.json: páginas, número impreso y figuras detectadas (rectángulo en puntos PDF y archivo).

Las figuras (fotos y dibujos vectoriales con sus rótulos) se recortan en docs/libro/img/<clave>/pNNNN-K.png;
el manifiesto guarda la ruta relativa a docs/libro/, que es donde viven los capítulos en Markdown.
NNNN es el número de página del PDF (1 = primera hoja del archivo).

Uso: python -m coursetools.extract_pages <pdf corregido> <carpeta de trabajo> <carpeta docs/libro> [clave ...]
Sin claves procesa todo. Claves: cap01..cap19, apA..apG.
"""

import json
import pathlib
import re
import sys
from typing import Any, cast

import pymupdf

PAGE_DPI = 150
FIG_DPI = 200


def sections(doc: pymupdf.Document) -> list[tuple[str, str, int, int]]:
    """(clave, título, primera página 0-based, última 0-based) de capítulos y apéndices."""
    toc = doc.get_toc()
    out = []
    for i, (_, title, page) in enumerate(toc):
        title = title.strip()
        nxt = toc[i + 1][2] - 2 if i + 1 < len(toc) else len(doc) - 1
        m = re.match(r'Capítulo (\d+)\. (.*)', title)
        if m:
            out.append((f'cap{int(m.group(1)):02d}', m.group(2), page - 1, nxt))
            continue
        m = re.match(r'Apéndice ([A-G])\. (.*)', title)
        if m:
            out.append((f'ap{m.group(1)}', m.group(2), page - 1, nxt))
    # El último capítulo de cada parte termina donde empieza la parte siguiente: nxt ya lo cubre.
    return out


def merge(rects: list[pymupdf.Rect], gap: float) -> list[pymupdf.Rect]:
    """Une los rectángulos que se tocan o quedan a menos de `gap` puntos, hasta que no quede ninguno por unir."""
    rects = [pymupdf.Rect(r) for r in rects]
    changed = True
    while changed:
        changed = False
        out = []
        while rects:
            r = rects.pop()
            for i, o in enumerate(out):
                if (r + (-gap, -gap, gap, gap)).intersects(o):
                    out[i] = o | r
                    changed = True
                    break
            else:
                out.append(r)
        rects = out
    return rects


def is_decoration(drawing: dict[str, Any], area: pymupdf.Rect) -> bool:
    """Marcas de corte, filetes de columna y los recuadros grises de "Ejemplo" o "Problema de práctica"."""
    r = drawing['rect']
    if r.get_area() >= 0.5 * area.get_area():
        return True
    if r.width >= 250 and r.height < 1.5:
        return True
    kinds = [i[0] for i in drawing['items']]
    if r.width >= 250 and len(kinds) <= 3 and set(kinds) == {'l'}:
        return True  # filete de fin de problema con su marca vertical
    fill = drawing.get('fill')
    if drawing['color'] is None and fill and [i[0] for i in drawing['items']] == ['re']:
        gray = max(fill) - min(fill) < 0.02 and 0.3 < fill[0] < 0.95
        if gray and (r.width >= 120 or r.width <= 8):
            return True
    return False


def text_lines(page: pymupdf.Page) -> list[tuple[pymupdf.Rect, str]]:
    """Devuelve las líneas de texto de la página como pares (rectángulo, texto)."""
    lines = []
    # get_text da un str o un dict según el formato pedido y su tipo no lo distingue: con 'dict' es un dict.
    contenido = cast('dict[str, Any]', page.get_text('dict'))
    for block in contenido['blocks']:
        for line in block.get('lines', []):
            text = ''.join(s['text'] for s in line['spans']).strip()
            if text:
                lines.append((pymupdf.Rect(line['bbox']), text))
    return lines


def figure_regions(page: pymupdf.Page) -> list[pymupdf.Rect]:
    """Detecta las figuras de la página: fotos y grupos de dibujos vectoriales, con sus rótulos."""
    area = page.rect
    lines = text_lines(page)
    images = []
    for info in page.get_image_info():
        r = pymupdf.Rect(info['bbox']) & area
        if r.width > 30 and r.height > 30 and r.get_area() < 0.9 * area.get_area():
            images.append(r)
    drawings = [d for d in page.get_drawings() if not is_decoration(d, area)]
    clusters = []
    if drawings:
        for r in page.cluster_drawings(drawings=drawings, x_tolerance=8, y_tolerance=8):
            parts = sum(1 for d in drawings if r.contains(d['rect']))
            if (r.width > 40 and r.height > 25) or (min(r.width, r.height) >= 20 and parts >= 5):
                clusters.append(pymupdf.Rect(r))
    regions = []
    for r in merge(clusters + images, 4):
        # Rótulos: líneas de texto cortas que caen en el borde o dentro del dibujo.
        grown = pymupdf.Rect(r)
        for lr, text in lines:
            if len(text) <= 25 and (r + (-14, -14, 14, 14)).contains(lr.tl + (lr.br - lr.tl) * 0.5):
                grown |= lr
        prose = sum(1 for lr, text in lines if len(text) > 45 and grown.contains(lr))
        if prose >= 3:
            # Recuadro de texto con fondo dibujado: conservar sólo las fotos que contiene.
            regions += [i for i in images if grown.contains(i)]
            continue
        regions.append((grown + (-3, -3, 3, 3)) & area)
    return merge(regions, 2)


def page_text(page: pymupdf.Page) -> str:
    """Devuelve el texto de la página por bloques, en orden de lectura aproximado."""
    blocks = page.get_text('blocks', sort=True)
    return '\n\n'.join(b[4].strip() for b in blocks if b[6] == 0 and b[4].strip())


def main(pdf: str, work_root: str | pathlib.Path, libro: str | pathlib.Path, keys: set[str]) -> None:
    """Procesa cada capítulo o apéndice pedido (todos si `keys` está vacío)."""
    doc = pymupdf.open(pdf)
    work_root, libro = pathlib.Path(work_root), pathlib.Path(libro)
    for key, title, first, last in sections(doc):
        if keys and key not in keys:
            continue
        work = work_root / key
        (work / 'pages').mkdir(parents=True, exist_ok=True)
        img = libro / 'img' / key
        img.mkdir(parents=True, exist_ok=True)
        manifest: dict[str, Any] = {'key': key, 'title': title, 'pdf_pages': [first + 1, last + 1], 'pages': []}
        for pno in range(first, last + 1):
            page = doc[pno]
            stem = f'p{pno + 1:04d}'
            page.get_pixmap(dpi=PAGE_DPI).save(work / 'pages' / f'{stem}.png')
            (work / 'pages' / f'{stem}.txt').write_text(page_text(page), encoding='utf-8')
            figures = []
            for k, r in enumerate(sorted(figure_regions(page), key=lambda r: (r.y0, r.x0)), 1):
                name = f'{stem}-{k}.png'
                page.get_pixmap(dpi=FIG_DPI, clip=r).save(img / name)
                figures.append({'file': f'img/{key}/{name}', 'rect': [round(v, 1) for v in r]})
            manifest['pages'].append({'pdf_page': pno + 1, 'label': page.get_label(), 'figures': figures})
        (work / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding='utf-8')
        nfig = sum(len(p['figures']) for p in manifest['pages'])
        print(f'{key}: {title} — páginas {first + 1}-{last + 1}, {nfig} figuras')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3], set(sys.argv[4:]))
