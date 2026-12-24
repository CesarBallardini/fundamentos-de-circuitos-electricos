"""Esquemas propios de las respuestas del capítulo 9: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap09 docs/respuestas/img/cap09
"""

import pathlib
import sys

from coursetools.figures.esquemas import AZUL, NOTA, corriente, dibujo, elm, guardar, nodo, secundario

ALTO = 4.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes


def _fuente(x: float, rotulo: str) -> None:
    """Fuente de tensión (+ arriba) de (x, 0) a (x, ALTO), con su rótulo a la izquierda."""
    elm.Line().up().at((x, 0)).length(0.5)
    elm.SourceV().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(ALTO)


def _rama(x: float, elemento: type[elm.Element], rotulo: str) -> None:
    """Un elemento vertical de (x, ALTO) a (x, 0), con su rótulo a la derecha y tramos de conductor."""
    elm.Line().down().at((x, ALTO)).length(0.5)
    elemento().down().label(rotulo, loc='bot')
    elm.Line().down().toy(0)


def problema_9_30(destinos: list[pathlib.Path]) -> None:
    """La tensión 100 cos(60t + 20°) V sobre el resistor de 40 kΩ en paralelo con el capacitor de 50 µF."""
    with dibujo() as d:
        _fuente(0, '$v$')
        elm.Line().right().at((0, ALTO)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        _rama(4, elm.Resistor, '40 kΩ')
        _rama(8, elm.Capacitor, '50 µF')
        corriente(d, (4, ALTO - 0.05), 'down', '$i_R$', loc='bot', largo=0.4)
        corriente(d, (8, ALTO - 0.05), 'down', '$i_C$', loc='bot', largo=0.4)
        secundario(4.0, -1.0, '$v = 100\\cos(60t + 20^\\circ)$ V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-9-30')


def problema_9_31(destinos: list[pathlib.Path]) -> None:
    """El RLC serie (80 Ω, 240 mH, 5 mF) alimentado con v = 10 cos 2t V."""
    with dibujo() as d:
        _fuente(0, '$v$')
        elm.Line().right().at((0, ALTO)).length(0.5)
        elm.Resistor().right().label('80 Ω', loc='top')
        elm.Inductor().right().label('240 mH', loc='top')
        elm.Line().right().tox(9)
        _rama(9, elm.Capacitor, '5 mF')
        elm.Line().left().at((9, 0)).tox(0)
        corriente(d, (0.6, ALTO), 'right', '$i$')
        secundario(4.5, -1.0, '$v = 10\\cos 2t$ V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-9-31')


def problema_9_33(destinos: list[pathlib.Path]) -> None:
    """El RL serie con la fuente de ca de 110 V; el resistor tiene 85 V y se busca la tensión del inductor."""
    with dibujo() as d:
        _fuente(0, '110 V')
        elm.Line().right().at((0, ALTO)).length(1.0)
        elm.Resistor().right().length(4.5).label('$R$', loc='top').label(('+', '85 V', '−'), loc='bot', color=AZUL)
        elm.Line().right().tox(8)
        elm.Line().down().length(0.5)
        elm.Inductor().down().length(3).label('$L$', loc='bot').label(('+', '$V_L$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        corriente(d, (0.6, ALTO), 'right', '$i$')
        secundario(4.0, -1.0, 'fuente de ca; módulos de tensión', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-9-33')


def _desfasador(serie: type[elm.Element], rotulo_serie: str, derivacion: type[elm.Element], rotulo: str) -> None:
    """Dos etapas iguales: la fuente v_i, un elemento en serie y otro en derivación por etapa; v_o en la segunda."""
    elm.Line().up().at((0, 0)).length(0.5)
    elm.SourceSin().up().label('$v_i$', loc='top', ofst=0.3)
    elm.Line().up().toy(ALTO)
    elm.Line().right().length(0.5)
    serie().right().label(rotulo_serie, loc='top')
    elm.Line().right().tox(4.5)
    serie().right().label(rotulo_serie, loc='top')
    elm.Line().right().tox(9)
    _rama(4.5, derivacion, rotulo)
    elm.Line().down().at((9, ALTO)).length(0.5)
    derivacion().down().label(rotulo, loc='bot').label(('+', '$v_o$', '−'), loc='top', color=AZUL)
    elm.Line().down().toy(0)
    elm.Line().left().at((9, 0)).tox(0)
    elm.Dot().at((4.5, ALTO))
    elm.Dot().at((4.5, 0))


def problema_9_74(destinos: list[pathlib.Path]) -> None:
    """El desfasador RL diseñado: dos etapas de 10 Ω en serie y 10 mH en derivación, a 1000 rad/s."""
    with dibujo() as d:
        _desfasador(elm.Resistor, '10 Ω', elm.Inductor, '10 mH')
        secundario(4.5, -1.0, 'diseño propio, a $\\omega = 1000$ rad/s', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-9-74')


def problema_9_75(destinos: list[pathlib.Path]) -> None:
    """El desfasador RC diseñado: dos etapas de 1 µF en serie y 1 kΩ en derivación, a 1000 rad/s."""
    with dibujo() as d:
        _desfasador(elm.Capacitor, '1 µF', elm.Resistor, '1 kΩ')
        secundario(4.5, -1.0, 'diseño propio, a $\\omega = 1000$ rad/s', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-9-75')


def problema_9_78(destinos: list[pathlib.Path]) -> None:
    """La bobina 8 + j6 Ω en serie con la reactancia capacitiva X, todo en paralelo con R; Zeq = 5∠0° Ω."""
    alto = 6.6
    with dibujo() as d:
        elm.Line().right().at((0, alto)).tox(7)
        elm.Line().right().at((0, 0)).tox(7)
        elm.Line().down().at((3.5, alto)).length(2.1)
        elm.Resistor().down().label('$R$', loc='bot').length(2.4)
        elm.Line().down().toy(0)
        elm.Line().down().at((7, alto)).length(0.3)
        elm.Resistor().down().length(2).label('8 Ω', loc='bot')
        elm.Inductor().down().length(2).label('$j6$ Ω', loc='bot')
        elm.Capacitor().down().length(2).label('$-jX$', loc='bot')
        elm.Line().down().toy(0)
        elm.Dot().at((3.5, alto))
        elm.Dot().at((3.5, 0))
        esquinas = ((6.2, 2.2), (9.4, 2.2), (9.4, alto - 0.1), (6.2, alto - 0.1), (6.2, 2.2))
        for desde, hasta in zip(esquinas, esquinas[1:], strict=False):
            elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)
        secundario(10.6, 4.4, 'bobina', fontsize=NOTA_PT)
        nodo((0, alto), '', abierto=True)
        nodo((0, 0), '', abierto=True)
        elm.Label().at((-0.2, alto / 2)).label('$\\mathbf{Z}_{eq} = 5\\angle 0^\\circ$ Ω', loc='left', color=AZUL)
    guardar(d, destinos, 'esquema-problema-9-78')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_9_30(destinos)
    problema_9_31(destinos)
    problema_9_33(destinos)
    problema_9_74(destinos)
    problema_9_75(destinos)
    problema_9_78(destinos)


if __name__ == '__main__':
    main()
