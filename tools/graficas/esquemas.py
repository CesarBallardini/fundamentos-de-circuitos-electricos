"""Estilo común de los esquemas de circuitos propios, dibujados con schemdraw (símbolos normalizados).

Cada script tools/graficas/capNN.py importa este módulo para que todos los esquemas del sitio y de las diapositivas
usen el mismo trazo, los mismos colores y el mismo tamaño de letra:

    from esquemas import AZUL, NARANJA, dibujo, elm, guardar

    with dibujo() as d:
        elm.SourceV().up().label('$V_s$')
        ...
    guardar(d, destinos, 'esquema-ejemplo-2-1')

Convenciones del dibujo (las mismas de tools/APUNTES.md):

- resistores en zigzag (estilo del libro); fuentes independientes en círculo, controladas en rombo;
- la tensión de un elemento se rotula con su + y su − en azul; las flechas de corriente van en naranja;
- los nodos con nombre llevan un punto y su rótulo en azul; la tierra, el símbolo de tierra.

Los ayudantes que usan varios capítulos viven acá (secundario, nodo, nodo_suelto, tierra, lazo, ohm, linea): un
script no los copia, los importa, y si necesita otra variante la pide con sus parámetros.
"""

from typing import TYPE_CHECKING, Any, TypedDict

import matplotlib

matplotlib.use('Agg')
import schemdraw  # noqa: E402
import schemdraw.elements as elm  # noqa: E402

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    import pathlib
    from collections.abc import Iterable

    from schemdraw.types import XY

schemdraw.use('matplotlib')

AZUL = '#257de0'
NARANJA = '#f47230'
TEXTO = '#191919'
TEXTO_2 = '#666666'


class Nota(TypedDict):
    """Las claves de NOTA, con su tipo, para que **NOTA llegue a label() de schemdraw con los tipos que pide."""

    color: str
    fontsize: float


# Los textos secundarios («carga», «línea», «datos supuestos»): gris y 16 pt.
NOTA: Nota = {'color': TEXTO_2, 'fontsize': 16}

__all__ = [
    'AZUL',
    'NARANJA',
    'NOTA',
    'Nota',
    'TEXTO',
    'TEXTO_2',
    'corriente',
    'dibujo',
    'elm',
    'guardar',
    'lazo',
    'linea',
    'nodo',
    'nodo_suelto',
    'ohm',
    'secundario',
    'tierra',
]


def dibujo() -> schemdraw.Drawing:
    """Un dibujo de schemdraw con el estilo común: trazo de 2.2, letra de 20 pt, unidad de 3."""
    d = schemdraw.Drawing(show=False)
    d.config(unit=3, fontsize=20, lw=2.2, color=TEXTO, font='DejaVu Sans', mathfont='dejavusans')
    return d


def corriente(
    d: schemdraw.Drawing,
    desde: XY,
    sentido: str,
    rotulo: str = '$i$',
    loc: str = 'top',
    largo: float = 0.8,
) -> elm.Element:
    """Una flecha naranja de corriente sobre un conductor, que arranca en desde y apunta en sentido.

    sentido es 'right', 'left', 'up' o 'down'; loc ubica el rótulo respecto de la flecha ('top' o 'bot').
    Se dibuja encima del conductor, así que basta con dejar un tramo recto de al menos 1 unidad. No mueve la
    posición actual del dibujo d: el elemento siguiente arranca donde terminó el anterior.
    """
    d.push()
    flecha: elm.Element = getattr(elm.Arrow(headwidth=0.4, headlength=0.45, lw=3), sentido)()
    flecha.at(desde).length(largo).color(NARANJA).label(rotulo, loc=loc, color=NARANJA, fontsize=22)
    d.pop()
    return flecha


def guardar(d: schemdraw.Drawing, destinos: Iterable[pathlib.Path], nombre: str) -> None:
    """Guarda el dibujo como <nombre>.png en cada carpeta de destino, a 150 ppp, como las gráficas."""
    for carpeta in destinos:
        d.save(str(carpeta / f'{nombre}.png'), dpi=150)


def secundario(x: float, y: float, texto: str, fontsize: float = NOTA['fontsize'], **opciones: Any) -> elm.Element:
    """Un texto secundario («carga», «línea», «datos supuestos») en gris, centrado en (x, y).

    Va a 16 pt; un esquema ancho, que se muestra más chico, pide más con fontsize. opciones pasa a label().
    """
    return elm.Label().at((x, y)).label(texto, color=NOTA['color'], fontsize=fontsize, **opciones)


def nodo(
    punto: XY,
    nombre: str,
    loc: str = 'top',
    ofst: XY | float | None = (0, 0.1),
    fontsize: float = 24,
    abierto: bool = False,
) -> elm.Element:
    """Un nodo con nombre: un punto azul (o un borne abierto) en punto y su rótulo en azul.

    loc y ofst ubican el rótulo como en label() de schemdraw; ofst=None deja el desplazamiento de schemdraw.
    """
    return elm.Dot(open=abierto, color=AZUL).at(punto).label(nombre, loc=loc, color=AZUL, fontsize=fontsize, ofst=ofst)


def nodo_suelto(x: float, y: float, nombre: str, ofst: tuple[float, float] = (0, 0.5)) -> elm.Element:
    """Un punto azul en (x, y) y el nombre del nodo como texto aparte, corrido ofst, para esquivar los conductores."""
    elm.Dot(color=AZUL).at((x, y))
    return elm.Label().at((x + ofst[0], y + ofst[1])).label(nombre, color=AZUL, fontsize=24)


def tierra(x: float, y: float, rotulo: str | None = '0', x_rotulo: float | None = None) -> None:
    """El símbolo de tierra en (x, y) con el rótulo del nodo de referencia abajo a la derecha (en x_rotulo).

    rotulo=None dibuja sólo el símbolo; sin x_rotulo, el rótulo va 0.6 a la derecha del símbolo.
    """
    elm.Ground().at((x, y))
    if rotulo is not None:
        x_rotulo = x + 0.6 if x_rotulo is None else x_rotulo
        elm.Label().at((x_rotulo, y - 0.7)).label(rotulo, color=AZUL, fontsize=24)


def lazo(x: float, y: float, nombre: str) -> elm.Element:
    """Una corriente de lazo horaria: un arco naranja con flecha centrado en (x, y) y su rótulo en el centro."""
    elm.LoopArrow(direction='cw', width=1.6, height=1.6).at((x, y)).color(NARANJA)
    return elm.Label().at((x, y)).label(nombre, color=NARANJA, fontsize=22)


def ohm(valor: float, reactiva: bool = False) -> str:
    """El rótulo de una resistencia o de una reactancia inductiva en ohmios: «9.6 Ω», «$j32$ Ω»."""
    return f'$j{valor:g}$ Ω' if reactiva else f'{valor:g} Ω'


def linea(sentido: str, resistencia: str, reactancia: str, loc: str = 'top') -> None:
    """Una línea corta, R y jX en serie, desde la posición actual en el sentido dado ('right', 'left', …)."""
    getattr(elm.Line(), sentido)().length(0.5)
    getattr(elm.Resistor(), sentido)().label(resistencia, loc=loc)
    getattr(elm.Line(), sentido)().length(0.5)
    getattr(elm.Inductor(), sentido)().label(reactancia, loc=loc)
    getattr(elm.Line(), sentido)().length(0.5)
