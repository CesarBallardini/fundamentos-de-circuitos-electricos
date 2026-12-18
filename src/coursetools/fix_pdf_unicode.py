"""Agrega mapas /ToUnicode a las fuentes matemáticas del PDF del libro.

Las fuentes "Mathematical Pi", "Grk", "Optr", "PBB", "Mtx", "Rads", "Fancy" e "ISUIP" del PDF no traen
correspondencia a Unicode: al extraer el texto, un signo igual sale como el carácter de control 0x04. Cada
copia embebida de una fuente reasigna los códigos, pero conserva el nombre del glifo en su tabla
/Differences (H11005 es "="). Este script arma, para cada copia, un CMap /ToUnicode a partir de esos nombres
(o del código, en las fuentes sin nombres útiles) y guarda un PDF nuevo del que cualquier extractor lee el
texto correcto.

Uso: python -m coursetools.fix_pdf_unicode <entrada.pdf> <salida.pdf>
"""

import collections
import re
import sys
from typing import TYPE_CHECKING

import pymupdf

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Callable

# Nombres de glifo de la familia Mathematical Pi (todas sus variantes comparten la nomenclatura).
MATHPI = {
    'H11001': '+',
    'H11002': '−',
    'H11003': '×',
    'H11005': '=',
    'H11006': '±',
    'H11008': '∝',
    'H11009': '∞',
    'H11017': '≤',
    'H11021': '<',
    'H11022': '>',
    'H11032': '′',
    'H11033': '″',
    'H11034': '°',
    'H11080': '÷',
    'H11084': '≥',
    'H11349': '≤',
    'H11350': '≥',
    'H11408': '/',
    'H11061': '≅',
    'H11229': '≃',
    'HS11005': '≠',
    'HS33527': '≠',
    'H17039': '■',
    'H11543': '°',
    'H11545': '+',
    'H11546': '−',
    'H11549': '=',
    'H11554': '·',
    'H9004': 'Δ',
    'H9016': 'Π',
    'H9024': 'Ω',
    'H9251': 'α',
    'H9252': 'β',
    'H9254': 'δ',
    'H9255': 'ε',
    'H9256': 'ζ',
    'H9258': 'θ',
    'H9261': 'λ',
    'H9262': 'μ',
    'H9265': 'ο',
    'H9266': 'π',
    'H9267': 'ρ',
    'H9268': 'σ',
    'H9270': 'τ',
    'H9271': 'υ',
    'H9275': 'ω',
    'H9278': 'φ',
    'H9280': 'ϵ',
    'H33358': 'ℓ',
    'H5129': 'ℓ',
    'H5133': 'ℓ',
    'H20648': '‖',
    'H20841': '|',
    'H20848': '∫',
    'H20857': '√',
    'H20862': '/',
    'H20900': '[',
    'H20901': ']',
    'H20904': '|',
    'H20910': '∫',
    'H20919': '|',
    'H33525': '√',
    'H33526': '√',
}

# Fuentes sin nombres útiles: clave "#<ord del carácter que da la codificación base>" o nombre de glifo.
BY_FONT = {
    'Grk': {
        '#97': 'α',
        '#98': 'β',
        '#99': 'ψ',
        '#100': 'δ',
        '#101': 'ε',
        '#102': 'φ',
        '#103': 'γ',
        '#104': 'η',
        '#107': 'κ',
        '#108': 'λ',
        '#109': 'μ',
        '#110': 'ν',
        '#111': 'ο',
        '#112': 'π',
        '#114': 'ρ',
        '#115': 'σ',
        '#116': 'τ',
        '#117': 'θ',
        '#118': 'ω',
        '#120': 'ξ',
        '#122': 'ζ',
        '#65': 'α',
        '#85': 'θ',
    },
    'Fancy': {'#70': 'ℱ', '#76': 'ℒ'},
    'ISUIP': {'#97': 'Σ'},
    'Optr': {
        '#108': '∠',
        '#111': '⋮',
        '#112': '…',
        '#161': '⟶',
        '#162': '≜',
        '#172': '',
        '#191': '′',
        '#223': '∏',
        '#35': '˙',
        '#36': '¨',
        '#47': 'ℓ',
        '#48': '∂',
        '#49': '⇒',
        '#51': '⇔',
        '#54': '<',
        '#55': '>',
        '#8211': '″',
        '#83': '→',
        '#86': '≪',
        '#87': '≫',
        'cent': 'Δ',
        'o': '⋮',
        'p': '…',
    },
    'PBB': {
        '#97': '(',
        '#98': ')',
        '#99': '[',
        '#100': ']',
        '#101': '{',
        '#103': '‖',
        '#163': '[',
        '#165': ']',
        '#167': ']',
        '#8805': '[',
        '#48': '|',
        '#96': '|',
        '#8224': '|',
        '#8226': '{',
        '#956': '{',
        '#51': '[',
        '#52': ']',
        '#53': '{',
        '#54': '}',
        '#55': '‖',
    },
    'Mtx': {
        '#98': '{',
        '#99': '{',
        '#100': '{',
        '#101': '{',
        '#102': '{',
        '#116': '}',
        '#103': '',
        '#105': '',
        '#50': '|',
        '#51': '|',
        '#52': '|',
        '#53': '|',
        '#66': '|',
        '#68': '|',
        '#69': '|',
        '#82': '|',
        '#84': '|',
        '#85': '|',
    },
}
MATH_PREFIXES = ('MathematicalPi', 'MathPi')


def table_for(base_font: str) -> dict[str, str] | None:
    """Devuelve la tabla de nombres/códigos de una fuente, o None si no es una fuente a corregir."""
    if base_font.startswith(MATH_PREFIXES):
        return MATHPI
    if base_font == 'Rads':
        return collections.defaultdict(lambda: '√')
    return BY_FONT.get(base_font)


def base_decoder(doc: pymupdf.Document, xref: int) -> Callable[[int], str]:
    """Decodifica un código con la codificación base de la fuente, como lo hace el extractor."""
    enc = doc.xref_get_key(xref, 'Encoding')
    name = enc[1]
    if enc[0] == 'xref':
        name = doc.xref_get_key(int(enc[1].split()[0]), 'BaseEncoding')[1]
    codec = 'mac_roman' if 'MacRoman' in name else 'cp1252'

    def decode(code: int) -> str:
        try:
            return bytes([code]).decode(codec)
        except UnicodeDecodeError:
            return chr(code)

    return decode


def differences(doc: pymupdf.Document, xref: int) -> dict[int, str]:
    """Devuelve el mapa código → nombre de glifo de la tabla /Differences de la fuente."""
    enc = doc.xref_get_key(xref, 'Encoding')
    if enc[0] != 'xref':
        return {}
    kind, value = doc.xref_get_key(int(enc[1].split()[0]), 'Differences')
    if kind != 'array':
        return {}
    out: dict[int, str] = {}
    code = 0
    for tok in re.findall(r'/[^\s/\[\]]+|\d+', value):
        if tok.startswith('/'):
            out[code] = tok[1:]
            code += 1
        else:
            code = int(tok)
    return out


def cmap(mapping: dict[int, str]) -> bytes:
    """Arma un CMap /ToUnicode con las correspondencias código → texto."""
    lines = [
        '/CIDInit /ProcSet findresource begin',
        '12 dict begin',
        'begincmap',
        '/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def',
        '/CMapName /Adobe-Identity-UCS def',
        '/CMapType 2 def',
        '1 begincodespacerange',
        '<00> <FF>',
        'endcodespacerange',
    ]
    items = sorted(mapping.items())
    for i in range(0, len(items), 100):
        chunk = items[i : i + 100]
        lines.append(f'{len(chunk)} beginbfchar')
        for code, text in chunk:
            hexed = ''.join(f'{ord(c):04X}' for c in text) if text else '200B'
            lines.append(f'<{code:02X}> <{hexed}>')
        lines.append('endbfchar')
    lines += ['endcmap', 'CMapName currentdict /CMap defineresource pop', 'end', 'end']
    return '\n'.join(lines).encode()


def main(src: str, dst: str) -> None:
    """Agrega /ToUnicode a cada fuente matemática de `src` y guarda el resultado en `dst`."""
    doc = pymupdf.open(src)
    xrefs: dict[int, str] = {}
    for pno in range(len(doc)):
        for font in doc.get_page_fonts(pno, full=True):
            xrefs[font[0]] = font[3].split('+')[-1]
    unknown: collections.Counter[tuple[str, str]] = collections.Counter()
    fixed = 0
    for xref, base_font in sorted(xrefs.items()):
        table = table_for(base_font)
        if table is None or doc.xref_get_key(xref, 'Subtype')[1] not in ('/Type1', '/TrueType'):
            continue
        diffs = differences(doc, xref)
        decode = base_decoder(doc, xref)
        first = int(doc.xref_get_key(xref, 'FirstChar')[1] or 0)
        last = int(doc.xref_get_key(xref, 'LastChar')[1] or 255)
        mapping: dict[int, str] = {}
        for code in range(first, last + 1):
            keys = [diffs[code]] if code in diffs else []
            keys.append(f'#{ord(decode(code))}')
            for key in keys:
                if key in table:
                    mapping[code] = table[key]
                    break
            else:
                if base_font.startswith(MATH_PREFIXES) and code in diffs:
                    unknown[(base_font, diffs[code])] += 1
        if mapping:
            stream = doc.get_new_xref()
            doc.update_object(stream, '<<>>')
            doc.update_stream(stream, cmap(mapping))
            doc.xref_set_key(xref, 'ToUnicode', f'{stream} 0 R')
            fixed += 1
    doc.save(dst, garbage=1, deflate=True)
    print(f'fuentes corregidas: {fixed}')
    for (font, name), n in unknown.most_common():
        print(f'sin mapeo: {font} {name} ({n} copias)')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
