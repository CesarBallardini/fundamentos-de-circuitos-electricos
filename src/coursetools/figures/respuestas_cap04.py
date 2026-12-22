"""Esquemas propios de las respuestas del capítulo 4: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap04 docs/respuestas/img/cap04
"""

import pathlib
import sys

from coursetools.figures.esquemas import AZUL, NOTA, corriente, dibujo, elm, guardar, nodo, secundario

ALTO = 4.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes


def _recuadro(x0: float, x1: float, y0: float, y1: float, texto: str) -> None:
    """Un recuadro de trazos de (x0, y0) a (x1, y1) con su texto gris centrado arriba."""
    esquinas = ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
    for desde, hasta in zip(esquinas, esquinas[1:], strict=False):
        elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)
    secundario((x0 + x1) / 2, y1 + 0.5, texto, fontsize=NOTA_PT)


def _thevenin(fuente: str, valor: str, resistencia: str) -> None:
    """Fuente de tensión (+ arriba) de (0, 0) a (0, ALTO) y su resistencia en serie hasta el borne a, en x = 5."""
    elm.Line().up().at((0, 0)).length(0.5)
    elm.SourceV().up().label(fuente, loc='top').label(valor, loc='bot')
    elm.Line().up().toy(ALTO)
    elm.Line().right().length(0.5)
    elm.Resistor().right().label(resistencia, loc='top')
    elm.Line().right().tox(5)
    elm.Line().left().at((5, 0)).tox(0)


def _bornes() -> None:
    """Los bornes a y b del equivalente, en x = 5."""
    nodo((5, ALTO), 'a', abierto=True)
    nodo((5, 0), 'b', loc='bottom', ofst=(0, -0.1), abierto=True)


def problema_4_82(destinos: list[pathlib.Path]) -> None:
    """La batería del problema 4.82 como equivalente de Thevenin, con la bombilla de 2 Ω en sus bornes.

    La batería da 12 V en vacío y 20 A en cortocircuito.
    """
    with dibujo() as d:
        _thevenin('$V_{Th}$', '12 V', '$R_{Th}$')
        elm.Line().right().at((5, ALTO)).tox(9)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('2 Ω', loc='top')
        elm.Line().down().toy(0)
        elm.Line().left().tox(5)
        corriente(d, (6.2, ALTO), 'right', '$i$')
        _recuadro(-2.2, 4.4, -0.6, ALTO + 1.4, 'batería')
        secundario(2.0, -1.4, '$i_{cc}$ = 20 A con a-b en corto', fontsize=NOTA_PT)
        secundario(10.7, ALTO / 2, 'bombilla', fontsize=NOTA_PT)
        _bornes()
    guardar(d, destinos, 'esquema-problema-4-82')


def problema_4_84(destinos: list[pathlib.Path]) -> None:
    """La batería del problema 4.84 (12 V en vacío) como equivalente de Thevenin, con 10.8 V sobre 4 Ω."""
    with dibujo() as d:
        _thevenin('$V_{Th}$', '12 V', '$R_{Th}$')
        elm.Line().right().at((5, ALTO)).tox(9)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('4 Ω', loc='top').label(('+', '$v$ = 10.8 V', '−'), loc='bot', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().left().tox(5)
        corriente(d, (6.2, ALTO), 'right', '$i$')
        _recuadro(-2.2, 4.4, -0.6, ALTO + 1.4, 'batería')
        _bornes()
    guardar(d, destinos, 'esquema-problema-4-84')


def problema_4_87(destinos: list[pathlib.Path]) -> None:
    """El transductor del problema 4.87 (Is en paralelo con Rs), el resistor R en serie y el amperímetro de 20 Ω."""
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(0.5)
        elm.SourceI().up().label('$I_s$', loc='top')
        elm.Line().up().toy(ALTO)
        elm.Line().right().tox(4)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('$R_s$', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        elm.Line().right().at((4, ALTO)).tox(6)
        elm.Line().right().at((4, 0)).tox(6)
        _recuadro(-1.8, 5.6, -0.6, ALTO + 1.4, 'transductor')

        elm.Line().right().at((6, ALTO)).length(0.5)
        elm.Resistor().right().label('$R$', loc='top')
        elm.Line().right().tox(13)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('20 Ω', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(6)
        corriente(d, (10.0, ALTO), 'right', '$i$')
        _recuadro(11.6, 15.6, -0.6, ALTO + 1.4, 'amperímetro')
        secundario(8.2, -1.4, '$R$ = 0, 2 kΩ o 4 kΩ', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-4-87')


def problema_4_95(destinos: list[pathlib.Path]) -> None:
    """La red lineal del problema 4.95 como equivalente de Thevenin y el voltímetro de 20 kΩ/V en sus bornes."""
    with dibujo() as d:
        _thevenin('$V_{Th}$', '', '$R_{Th}$')
        elm.Line().right().at((5, ALTO)).tox(9)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('$R_m$', loc='top').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().left().tox(5)
        _recuadro(-2.2, 4.4, -0.6, ALTO + 1.4, 'red lineal')
        _recuadro(7.6, 12.6, -0.6, ALTO + 1.4, 'voltímetro')
        secundario(5.2, -1.5, 'escala de 10 V: $R_m$ = 200 kΩ, $v$ = 4 V', fontsize=NOTA_PT)
        secundario(5.2, -2.4, 'escala de 50 V: $R_m$ = 1 MΩ, $v$ = 5 V', fontsize=NOTA_PT)
        _bornes()
    guardar(d, destinos, 'esquema-problema-4-95')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_4_82(destinos)
    problema_4_84(destinos)
    problema_4_87(destinos)
    problema_4_95(destinos)


if __name__ == '__main__':
    main()
