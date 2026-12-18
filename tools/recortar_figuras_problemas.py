"""Recorta del libro las figuras de los problemas de fin de capítulo, para las páginas de respuestas.

Uso: python tools/recortar_figuras_problemas.py capNN

Lee book/work/sadiku-unicode.pdf y book/work/capNN/manifest.json (las páginas del capítulo) y escribe:

- docs/respuestas/img/capNN/fig-N-MM.png: cada figura que usa algún problema, sin el pie, a 200 ppp;
- docs/respuestas/src/capNN/figuras.json: {"2.4": ["2.68"], …}, las figuras de cada problema.

Las figuras de un problema son las que cita su enunciado («figura 2.68», «figuras 2.70 y 2.71») más las que
lo nombran en el pie («Para los problemas 2.30 y 2.31»). El enunciado de un problema va desde su número en
negrita hasta el número siguiente, en orden de lectura (página, columna, renglón), a partir del encabezado
«Problemas». Un problema sin figura cuyo enunciado empieza «Resuelva el problema X» o «Repita el problema X»
(o «el problema anterior») hereda las figuras de X.

El recorte de una figura es la franja de su columna que queda entre el último renglón de texto (letra de 9 pt o
más) que hay encima del pie «Figura N.MM» y el pie mismo: abarca los dibujos, las imágenes y los rótulos (letra
más chica) de esa franja, salvo los íconos de PSpice y MATLAB, y se extiende a la otra columna si el dibujo la
invade (figuras anchas). Si no hay texto encima (la figura empieza arriba de la columna) y al pie de la
columna anterior quedan dibujos sin pie, la figura viene partida: las dos partes se apilan en una sola imagen.

Lo que el automático no resuelve se corrige en docs/respuestas/src/capNN/figuras_ajustes.json, que puede tener:

- "pies": {"6.5": "6.51"}, el número de una figura cuyo pie trae otro (el libro imprimió «Figura 6.5» debajo
  de la figura 6.51): el pie y los problemas que nombra pasan a la figura correcta;
- "problemas": {"2.30": ["2.94"]}, la lista de figuras de un problema, en lugar de la automática ([] la quita);
- "rectangulos": {"2.75": [[96, x0, y0, x1, y1]]}, el recorte de una figura: una o más partes, cada una con su
  página del PDF y su rectángulo en puntos PDF, que se apilan de arriba abajo;
- "notas": {"4.28": "…"}, el porqué de cada ajuste (el programa no las lee).

El programa informa en qué difieren las citas del enunciado y los pies, para revisarlo a mano.
"""

import json
import pathlib
import re
import sys
import unicodedata
from typing import TYPE_CHECKING, Any, cast

import pymupdf

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Container

ROOT = pathlib.Path(__file__).resolve().parent.parent
# Con python -I la carpeta del script no está en sys.path.
sys.path.insert(0, str(ROOT / 'tools'))
from extract_pages import is_decoration  # noqa: E402

PDF = ROOT / 'book' / 'work' / 'sadiku-unicode.pdf'
DPI = 200
TEXTO_PT = 8.9  # el texto corrido va en 9 pt; los rótulos de las figuras, en 8 pt o menos
MARGEN_PT = 3  # aire alrededor del recorte
ENCABEZADO_PT = 60  # el título corrido de la página queda por encima de esta altura
ICONO_PT = 20  # cada pieza de un ícono de PSpice o MATLAB mide esto o menos
ICONO_PIEZAS = 3  # y el ícono tiene al menos tantas piezas
CONTACTO_PT = 8  # piezas a esta distancia o menos son parte del mismo dibujo
AFUERA_PT = 20  # una decoración de la página sale del recorte más que esto; un cable de la figura, apenas

# Una pieza de una figura: su rectángulo y si es sólo relleno o una imagen chica (ver elementos()).
type Pieza = tuple[pymupdf.Rect, bool]
# Una parte del recorte de una figura: la página del PDF (1 = primera hoja) y el rectángulo en puntos PDF.
type Parte = tuple[int, pymupdf.Rect]


def citas(texto: str) -> list[str]:
    """Números de figura que cita un texto: «figura 2.68», «figuras 2.70 y 2.71», «figuras 2.5, 2.6 y 2.7»."""
    numeros = []
    for grupo in re.finditer(r'\bfiguras?\s+(\d+\.\d+(?:\s*(?:,|y|e)\s*\d+\.\d+)*)', texto, re.IGNORECASE):
        numeros += re.findall(r'\d+\.\d+', grupo.group(1))
    return numeros


def problemas_del_pie(texto: str) -> list[str]:
    """Problemas que nombra un pie de figura: «Para los problemas 2.30 y 2.31.» da ['2.30', '2.31']."""
    grupo = re.search(r'\bproblemas?\s+(\d+\.\d+(?:\s*(?:,|y|e)\s*\d+\.\d+)*)', texto, re.IGNORECASE)
    return re.findall(r'\d+\.\d+', grupo.group(1)) if grupo else []


def clave_numerica(numero: str) -> tuple[int, ...]:
    """Orden natural de «2.9» antes de «2.10»."""
    return tuple(int(parte) for parte in numero.split('.'))


class Renglon:
    """Un renglón de texto del PDF con su página, rectángulo, texto y tipo de letra."""

    def __init__(self, pagina: int, linea: dict[str, Any], mitad: float) -> None:
        """Arma el renglón desde una línea de page.get_text('dict')."""
        spans = [s for s in linea['spans'] if s['text'].strip()]
        self.pagina = pagina
        self.rect = pymupdf.Rect(linea['bbox'])
        # Línea de base: el número del problema y su texto comparten la línea de base aunque sus rectángulos no
        # tengan la misma altura.
        self.base = spans[0]['origin'][1] if spans else self.rect.y1
        # NFKC deshace las ligaduras («ﬁgura» → «figura»), que el PDF usa desde el capítulo 7.
        self.texto = unicodedata.normalize('NFKC', ''.join(s['text'] for s in linea['spans'])).strip()
        self.columna = 0 if (self.rect.x0 + self.rect.x1) / 2 < mitad else 1
        # Texto corrido: al menos cuatro caracteres en letra de 9 pt o más (un rótulo «v» de 9 pt no cuenta).
        # Un renglón largo en letra chica (la nota «* Un asterisco indica un problema difícil.») también es texto.
        self.es_texto = sum(len(s['text'].strip()) for s in spans if s['size'] >= TEXTO_PT) >= 4
        self.es_texto = self.es_texto or len(self.texto) > 35
        self.letra_de_texto = any(s['size'] >= TEXTO_PT for s in spans)
        # El asterisco de los problemas difíciles («*3.27») va en letra común: cuenta la letra del número.
        cabeza = [s for s in spans if s['text'].strip() != '*'] or spans
        self.negrita = bool(cabeza) and 'Bold' in cabeza[0]['font']
        self.fuente = cabeza[0]['font'] if cabeza else ''
        self.tamano = max((s['size'] for s in spans), default=0)

    def pie(self) -> str | None:
        """El número de figura si el renglón es un pie «Figura N.MM»; si no, None.

        Vale también «Figure N.MM»: el libro dejó en inglés el pie de la figura 17.58.
        """
        m = re.fullmatch(r'Figur[ae] (\d+\.\d+)', self.texto)
        return m.group(1) if m and self.negrita else None

    def numero_de_problema(self, capitulo: int | str) -> str | None:
        """El número «N.MM» si el renglón empieza un problema (número en negrita al comienzo); si no, None.

        Con asterisco basta la Times: el libro compuso «*5.18» en redonda.
        """
        m = re.match(rf'(\*?)({capitulo}\.\d+)\b', self.texto)
        if m and self.fuente.startswith('Times') and (self.negrita or m.group(1)):
            return m.group(2)
        return None


def renglones(pagina: pymupdf.Page) -> list[Renglon]:
    """Los renglones de la página, sin el título corrido ni el pie de página."""
    mitad = pagina.rect.width / 2
    if pagina.number is None:
        raise ValueError('la página no pertenece a un documento')
    out = []
    # get_text da un str o un dict según el formato pedido y su tipo no lo distingue: con 'dict' es un dict.
    contenido = cast('dict[str, Any]', pagina.get_text('dict'))
    for bloque in contenido['blocks']:
        for linea in bloque.get('lines', []):
            r = Renglon(pagina.number + 1, linea, mitad)
            if r.texto and r.rect.y0 > ENCABEZADO_PT and r.fuente != 'Arial':
                out.append(r)
    # El último renglón de un enunciado puede ser corto («Req.», «1 Ω.»): cuenta como texto si va pegado debajo
    # de un renglón de texto de su columna (a 3 pt o menos).
    out.sort(key=lambda r: (r.columna, r.rect.y0))
    for r in out:
        if not r.es_texto and r.letra_de_texto:
            r.es_texto = any(
                o.es_texto
                and o.columna == r.columna
                and -3 <= r.rect.y0 - o.rect.y1 <= 3
                and o.rect.x0 < r.rect.x1
                and r.rect.x0 < o.rect.x1
                for o in out
            )
    return out


def orden_de_lectura(lineas: list[Renglon]) -> list[Renglon]:
    """Los renglones por columna y de arriba abajo; los de una misma línea de base (±2 pt), de izquierda a derecha."""
    filas: list[list[Renglon]] = []
    for r in sorted(lineas, key=lambda r: (r.columna, r.base)):
        if filas and filas[-1][0].columna == r.columna and abs(r.base - filas[-1][0].base) < 2:
            filas[-1].append(r)
        else:
            filas.append([r])
    return [r for fila in filas for r in sorted(fila, key=lambda r: r.rect.x0)]


def paginas_del_capitulo(clave: str) -> list[int]:
    """Primera y última página del capítulo (numeración del PDF, 1 = primera hoja) según su manifiesto."""
    manifiesto = json.loads((ROOT / 'book' / 'work' / clave / 'manifest.json').read_text(encoding='utf-8'))
    return manifiesto['pdf_pages']


def leyenda(lineas: list[Renglon], i: int) -> list[Renglon]:
    """Los renglones de la leyenda del pie lineas[i] («Para el problema 2.4.»): pegados debajo, en su columna."""
    out: list[Renglon] = []
    for r in lineas[i + 1 :]:
        anterior = out[-1] if out else lineas[i]
        if r.columna != anterior.columna or not 0 <= r.base - anterior.base <= 14 or r.pie() or r.negrita:
            break
        out.append(r)
    return out


def enunciados(
    doc: pymupdf.Document, clave: str, capitulo: int | str
) -> tuple[dict[str, str], dict[str, tuple[int, pymupdf.Rect]], dict[str, list[str]]]:
    """Lee los problemas del capítulo, desde el encabezado «Problemas» hasta el final.

    Devuelve tres diccionarios: {problema: texto del enunciado}, {figura: (página, rectángulo de su pie)} para
    todas las figuras del capítulo y {figura: [problemas que nombra la leyenda de su pie]} para las de los
    problemas.
    """
    primera, ultima = paginas_del_capitulo(clave)
    textos: dict[str, list[str]] = {}
    pies: dict[str, tuple[int, pymupdf.Rect]] = {}
    nombrados: dict[str, list[str]] = {}
    actual = None
    inicio = None  # altura del encabezado «Problemas» en su página; después, 0
    for numero in range(primera, ultima + 1):
        lineas = orden_de_lectura(renglones(doc[numero - 1]))
        if inicio is None:
            # El encabezado puede llevar la llamada de una nota al pie («Problemas1», capítulo 12).
            encabezado = [r for r in lineas if re.fullmatch(r'Problemas\d*', r.texto) and r.tamano >= 12]
            inicio = encabezado[0].rect.y1 if encabezado else None
        else:
            inicio = 0
        de_leyenda = set()
        for i, r in enumerate(lineas):
            figura = r.pie()
            if figura:
                pies[figura] = (numero, r.rect)
                if inicio is not None and r.rect.y0 >= inicio:
                    renglones_de_leyenda = leyenda(lineas, i)
                    de_leyenda |= {id(x) for x in renglones_de_leyenda}
                    nombrados[figura] = problemas_del_pie(' '.join(x.texto for x in renglones_de_leyenda))
                continue
            if inicio is None or r.rect.y0 < inicio or id(r) in de_leyenda:
                continue
            problema = r.numero_de_problema(capitulo)
            if problema:
                actual = problema
                textos[actual] = []
            if actual and r.es_texto:
                textos[actual].append(r.texto)
    unidos = {p: re.sub(r'(\w)- (\w)', r'\1\2', ' '.join(t)) for p, t in textos.items()}
    return unidos, pies, nombrados


def figuras_por_problema(textos: dict[str, str], nombrados: dict[str, list[str]]) -> dict[str, list[str]]:
    """Las figuras de cada problema: las que cita su enunciado más las que lo nombran en el pie."""
    figuras = {p: list(dict.fromkeys(citas(t))) for p, t in textos.items()}
    for figura, problemas in nombrados.items():
        for p in problemas:
            if p in figuras and figura not in figuras[p]:
                figuras[p].append(figura)
    return {p: sorted(f, key=clave_numerica) for p, f in figuras.items() if f}


def problema_que_repite(problema: str, texto: str) -> str | None:
    """El problema X si el enunciado empieza «Resuelva el problema X» o «Repita el problema X» (o «… anterior»)."""
    m = re.match(r'\*?\s*\d+\.\d+\s+(?:Resuelva|Repita)\s+(?:de nuevo\s+)?el\s+problema\s+(\d+\.\d+|anterior)', texto)
    if not m:
        return None
    if m.group(1) != 'anterior':
        return m.group(1)
    capitulo, numero = problema.split('.')
    return f'{capitulo}.{int(numero) - 1}'


def heredar(textos: dict[str, str], figuras: dict[str, list[str]], fijas: Container[str] = ()) -> dict[str, list[str]]:
    """Un problema sin figura que repite otro («Repita el problema 2.30 …») hereda las figuras de ese otro.

    fijas son los problemas cuya lista se fijó a mano en figuras_ajustes.json: no heredan. Se recorre en orden,
    así que una cadena de repeticiones hereda de punta a punta.
    """
    for p in sorted(textos, key=clave_numerica):
        x = problema_que_repite(p, textos[p])
        if x and p not in fijas and not figuras.get(p) and figuras.get(x):
            figuras[p] = list(figuras[x])
    return figuras


def diferencias(textos: dict[str, str], nombrados: dict[str, list[str]]) -> list[str]:
    """Avisos: figuras citadas por un enunciado que su pie no nombra, y al revés."""
    avisos = []
    for p, texto in textos.items():
        for figura in dict.fromkeys(citas(texto)):
            if figura in nombrados and p not in nombrados[figura]:
                avisos.append(f'{p}: cita la figura {figura}, cuyo pie nombra {nombrados[figura] or "nada"}')
    for figura, problemas in nombrados.items():
        for p in problemas:
            if p in textos and figura not in citas(textos[p]):
                avisos.append(f'{p}: el pie de la figura {figura} lo nombra, pero el enunciado no la cita')
    return avisos


def caja(dibujo: dict[str, Any]) -> pymupdf.Rect:
    """El rectángulo de un dibujo, con todos los puntos de su trazado.

    PyMuPDF a veces da uno más chico: en la figura 17.57 el eje vertical va en el mismo trazado que el horizontal
    y el rectángulo sólo abarca este.
    """
    r = pymupdf.Rect(dibujo['rect'])
    for item in dibujo['items']:
        if item[0] in ('l', 'c'):
            for punto in item[1:]:
                r |= punto
    return r


def elementos(pagina: pymupdf.Page) -> list[Pieza]:
    """Piezas (rectángulo, es_relleno) de los dibujos (sin filetes ni recuadros) y de las imágenes de la página.

    es_relleno marca las piezas chicas que son sólo relleno, sin trazo, o imágenes chicas: de eso están hechos los
    íconos de PSpice y MATLAB («ps», «ML») que el libro pone junto a algunos problemas.
    """
    area = pagina.rect

    def chica(r: pymupdf.Rect) -> bool:
        return r.width <= ICONO_PT and r.height <= ICONO_PT

    piezas: list[Pieza] = []
    for d in pagina.get_drawings():
        if not is_decoration(d, area):
            r = caja(d)
            piezas.append((r, d['color'] is None and d.get('fill') is not None and chica(r)))
    for info in pagina.get_image_info():
        r = pymupdf.Rect(info['bbox']) & area
        if not r.is_empty and r.get_area() < 0.9 * area.get_area():
            piezas.append((r, chica(r)))
    return piezas


def columna(x: float, mitad: float) -> tuple[float, float]:
    """Límites (x0, x1) de la columna que contiene la abscisa x."""
    return (0, mitad) if x < mitad else (mitad, 2 * mitad)


def cerca(a: pymupdf.Rect, b: pymupdf.Rect, distancia: float) -> bool:
    """Si dos rectángulos están a `distancia` o menos (por coordenadas: un cable recto tiene alto o ancho nulo)."""
    return (
        a.x0 - distancia <= b.x1 and b.x0 <= a.x1 + distancia and a.y0 - distancia <= b.y1 and b.y0 <= a.y1 + distancia
    )


def grupos(rects: list[pymupdf.Rect], distancia: float) -> list[list[int]]:
    """Índices de los rectángulos agrupados por contacto (a `distancia` o menos, de forma transitiva)."""
    padre = list(range(len(rects)))

    def raiz(i: int) -> int:
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i

    for i, a in enumerate(rects):
        for j in range(i + 1, len(rects)):
            if cerca(a, rects[j], distancia):
                padre[raiz(i)] = raiz(j)
    out: dict[int, list[int]] = {}
    for i in range(len(rects)):
        out.setdefault(raiz(i), []).append(i)
    return list(out.values())


def es_icono(piezas: list[Pieza]) -> bool:
    """Si un grupo de piezas es un ícono de PSpice o MATLAB: chico y hecho sólo de rellenos o imágenes chicas."""
    rects = [r for r, _ in piezas]
    ancho = max(r.x1 for r in rects) - min(r.x0 for r in rects)
    alto = max(r.y1 for r in rects) - min(r.y0 for r in rects)
    return all(relleno for _, relleno in piezas) and ancho <= 3 * ICONO_PT and alto <= 1.5 * ICONO_PT


def recuadro(
    pagina: pymupdf.Page, lineas: list[Renglon], x0: float, x1: float, arriba: float, abajo: float
) -> pymupdf.Rect | None:
    """Rectángulo de la figura que está en la franja [x0, x1) × (arriba, abajo), o None si no hay nada.

    Abarca los dibujos, imágenes y rótulos con centro en la franja (menos los íconos de PSpice y MATLAB) y, si la
    figura es más ancha que su columna, las piezas de la otra columna que se tocan con ella, siempre que queden
    debajo del último renglón de texto de esa columna.
    """
    mitad = pagina.rect.width / 2
    topes: dict[int, float] = {}
    for c in (0, 1):
        cx0, cx1 = columna(c * mitad, mitad)
        if cx0 == x0:
            topes[c] = arriba
        else:
            textos = [r.rect.y1 for r in lineas if r.es_texto and cx0 <= (r.rect.x0 + r.rect.x1) / 2 < cx1]
            topes[c] = max([y for y in textos if y <= abajo - 1], default=ENCABEZADO_PT)
    piezas = elementos(pagina) + [(r.rect, False) for r in lineas if not r.es_texto]

    def candidata(r: pymupdf.Rect) -> bool:
        cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
        return topes[0 if cx < mitad else 1] < cy < abajo

    # Piezas de una figura ancha de más arriba, cuyo pie está en la otra columna: lo que se toque con ellas es
    # el resto de esa figura, no la que se busca (las dos ocupan la parte de arriba de esta columna). Cuentan
    # las que entran en la otra columna más de CONTACTO_PT: la punta de un eje de esta figura (18.35) pasa
    # apenas la mitad.
    otra = 1 if x0 < mitad else 0

    def de_la_otra(r: pymupdf.Rect) -> bool:
        adentro = r.x1 - mitad if otra else mitad - r.x0
        return ((r.x0 + r.x1) / 2 >= mitad) == otra and adentro > CONTACTO_PT and (r.y0 + r.y1) / 2 <= topes[otra]

    arriba_de_la_otra = [r for r, _ in piezas if de_la_otra(r)]
    piezas = [p for p in piezas if candidata(p[0])]
    dentro: list[pymupdf.Rect] = []
    for grupo in grupos([r for r, _ in piezas], CONTACTO_PT):
        semillas = [i for i in grupo if x0 <= (piezas[i][0].x0 + piezas[i][0].x1) / 2 < x1]
        ajena = any(cerca(piezas[i][0], r, CONTACTO_PT) for i in grupo for r in arriba_de_la_otra)
        if semillas and not ajena and not es_icono([piezas[i] for i in grupo]):
            dentro += [piezas[i][0] for i in grupo]
    if not dentro:
        return None
    return pymupdf.Rect(
        min(r.x0 for r in dentro) - MARGEN_PT,
        max(min(r.y0 for r in dentro) - MARGEN_PT, arriba + 0.5),
        max(r.x1 for r in dentro) + MARGEN_PT,
        min(max(r.y1 for r in dentro) + MARGEN_PT, abajo - 0.5),
    )


def recortes(doc: pymupdf.Document, numero: int, pie: pymupdf.Rect) -> list[Parte]:
    """Las partes [(página, rectángulo)] de la figura cuyo pie está en `pie`, de arriba abajo.

    La parte principal es la franja de la columna entre el último renglón de texto de encima y el pie. Si la
    figura empieza arriba de la columna (no hay texto encima), puede venir partida: los dibujos que quedan al pie
    de la columna anterior, debajo de su último renglón de texto, son su primera parte.
    """
    pagina = doc[numero - 1]
    mitad = pagina.rect.width / 2
    lineas = renglones(pagina)
    x0, x1 = columna((pie.x0 + pie.x1) / 2, mitad)
    textos = [r.rect.y1 for r in lineas if r.es_texto and x0 <= (r.rect.x0 + r.rect.x1) / 2 < x1]
    arriba = max([y for y in textos if y <= pie.y0 - 1], default=None)
    principal = recuadro(pagina, lineas, x0, x1, arriba or ENCABEZADO_PT, pie.y0)
    partes = [(numero, principal)] if principal else []
    if arriba is None:
        anterior, x = (numero, 0) if x0 > 0 else (numero - 1, 2 * mitad - 1)
        pagina = doc[anterior - 1]
        lineas = renglones(pagina)
        x0, x1 = columna(x, pagina.rect.width / 2)
        textos = [r.rect.y1 for r in lineas if r.es_texto and x0 <= (r.rect.x0 + r.rect.x1) / 2 < x1]
        resto = recuadro(pagina, lineas, x0, x1, max(textos, default=ENCABEZADO_PT), pagina.rect.height)
        # Si esos dibujos tocan la otra columna son la mitad de una figura ancha que tiene su propio pie.
        otra = [r for r, _ in elementos(pagina) if not x0 <= (r.x0 + r.x1) / 2 < x1]
        if resto and not any(cerca(resto, r, CONTACTO_PT) for r in otra):
            partes.insert(0, (anterior, resto))
    return partes


def iconos(pagina: pymupdf.Page, rect: pymupdf.Rect) -> list[pymupdf.Rect]:
    """Rectángulos de los íconos de PSpice y MATLAB que tocan `rect` (el recorte puede abarcarlos en parte).

    Los grupos salen de todas las piezas de la página, para que un ícono cortado por el borde se reconozca entero;
    un ícono tiene varias piezas, así que una sola (la punta de flecha de un eje) no cuenta. Los rótulos entran
    como en recuadro(): un borne con su tierra, hecho de rellenos, se pega al «−» de su rótulo y no es un ícono.
    """
    piezas = elementos(pagina) + [(r.rect, False) for r in renglones(pagina) if not r.es_texto]
    out: list[pymupdf.Rect] = []
    for grupo in grupos([r for r, _ in piezas], CONTACTO_PT):
        if len(grupo) >= ICONO_PIEZAS and es_icono([piezas[i] for i in grupo]):
            caja = pymupdf.Rect(*[f(piezas[i][0][k] for i in grupo) for k, f in enumerate((min, min, max, max))])
            if caja.intersects(rect):
                out.append(caja)
    return out


def decoraciones(pagina: pymupdf.Page, rect: pymupdf.Rect) -> list[pymupdf.Rect]:
    """Rectángulos de las decoraciones de la página que entran en `rect` desde afuera.

    Son filetes o la barra gris de «Problema de práctica», que salen del recorte más de AFUERA_PT. Algún cable
    de la figura que is_decoration() toma por filete asoma apenas del recorte, y queda.
    """
    out: list[pymupdf.Rect] = []
    for d in pagina.get_drawings():
        r = pymupdf.Rect(d['rect'])
        afuera = max(rect.x0 - r.x0, r.x1 - rect.x1, rect.y0 - r.y0, r.y1 - rect.y1)
        if is_decoration(d, pagina.rect) and r.intersects(rect) and afuera > AFUERA_PT and not r.contains(rect):
            out.append(r)
    return out


def recortar(pagina: pymupdf.Page, rect: pymupdf.Rect) -> pymupdf.Pixmap:
    """El recorte a DPI, con los íconos de PSpice y MATLAB y las decoraciones de la página pintados de blanco."""
    pixmap = pagina.get_pixmap(dpi=DPI, clip=rect)
    for icono in iconos(pagina, rect) + decoraciones(pagina, rect):
        tapa = (icono + (-1, -1, 1, 1)) * pymupdf.Matrix(DPI / 72, DPI / 72)
        tapa = tapa.irect & pixmap.irect
        if not tapa.is_empty:
            pixmap.set_rect(tapa, (255, 255, 255))
    return pixmap


def imagen(doc: pymupdf.Document, partes: list[Parte]) -> pymupdf.Pixmap:
    """Las partes recortadas a DPI y apiladas de arriba abajo, centradas, con un espacio blanco entre ellas."""
    pixmaps = [recortar(doc[numero - 1], rect) for numero, rect in partes]
    if len(pixmaps) == 1:
        return pixmaps[0]
    hueco = DPI // 10
    ancho = max(p.width for p in pixmaps)
    alto = sum(p.height for p in pixmaps) + hueco * (len(pixmaps) - 1)
    hoja = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, ancho, alto), False)
    hoja.clear_with(255)
    hoja.set_dpi(DPI, DPI)
    y = 0
    for p in pixmaps:
        p.set_origin((ancho - p.width) // 2, y)
        hoja.copy(p, p.irect)
        y += p.height + hueco
    return hoja


def ajustes(clave: str) -> dict[str, Any]:
    """Las correcciones a mano del capítulo (figuras_ajustes.json), o vacías si no hay."""
    ruta = ROOT / 'docs' / 'respuestas' / 'src' / clave / 'figuras_ajustes.json'
    if not ruta.exists():
        return {}
    return json.loads(ruta.read_text(encoding='utf-8'))


def main(clave: str) -> None:
    """Recorta las figuras del capítulo y escribe figuras.json."""
    capitulo = int(clave[3:]) if clave.startswith('cap') else clave[2:]
    doc = pymupdf.open(PDF)
    textos, pies, nombrados = enunciados(doc, clave, capitulo)
    a_mano = ajustes(clave)
    for impreso, figura in a_mano.get('pies', {}).items():
        pies[figura] = pies.pop(impreso)
        nombrados[figura] = nombrados.pop(impreso, [])
    figuras = figuras_por_problema(textos, nombrados)
    for aviso in diferencias(textos, nombrados):
        print(f'aviso: {aviso}')
    for p, lista in a_mano.get('problemas', {}).items():
        figuras[p] = lista
    figuras = heredar(textos, figuras, a_mano.get('problemas', {}))
    figuras = {p: figuras[p] for p in sorted(figuras, key=clave_numerica) if figuras[p]}
    carpeta = ROOT / 'docs' / 'respuestas' / 'img' / clave
    carpeta.mkdir(parents=True, exist_ok=True)
    for figura in sorted({f for lista in figuras.values() for f in lista}, key=clave_numerica):
        if figura not in pies:
            raise SystemExit(f'no se encontró el pie de la figura {figura}')
        manual = a_mano.get('rectangulos', {}).get(figura)
        partes = [(int(p[0]), pymupdf.Rect(p[1:])) for p in manual] if manual else recortes(doc, *pies[figura])
        if not partes:
            raise SystemExit(f'figura {figura}: no hay dibujo encima del pie (página {pies[figura][0]})')
        salida = carpeta / f'fig-{figura.replace(".", "-")}.png'
        imagen(doc, partes).save(salida)
        origen = 'a mano' if manual else 'automático'
        detalle = '; '.join(f'página {n}, {[round(v, 1) for v in r]}' for n, r in partes)
        print(f'{salida.relative_to(ROOT).as_posix()}: {detalle} ({origen})')
    ruta = ROOT / 'docs' / 'respuestas' / 'src' / clave / 'figuras.json'
    ruta.write_text(json.dumps(figuras, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    print(f'{ruta.relative_to(ROOT).as_posix()}: {len(figuras)} problemas con figura')


if __name__ == '__main__':
    main(*sys.argv[1:])
