"""Esquemas propios de las respuestas del capítulo 7: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap07 docs/respuestas/img/cap07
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


def _fuente_y_llave(rotulo: str, valor: str, x_carga: float) -> None:
    """Fuente de tensión (+ arriba) de (0, 0) a (0, ALTO) y una llave que se cierra en t = 0 hacia x_carga."""
    elm.Line().up().at((0, 0)).length(0.5)
    elm.SourceV().up().label(rotulo, loc='top').label(valor, loc='bot')
    elm.Line().up().toy(ALTO)
    elm.Line().right().length(0.5)
    elm.Switch(action='close').right().label('$t = 0$', loc='top')
    elm.Line().right().tox(x_carga)
    elm.Line().left().at((x_carga, 0)).tox(0)


def problema_7_83(destinos: list[pathlib.Path]) -> None:
    """La fuente de 120 V, la llave, el resistor de 34 MΩ y el capacitor de 15 µF, todos en serie."""
    with dibujo() as d:
        _fuente_y_llave('120 V', '', 7.5)
        elm.Line().down().at((7.5, ALTO)).length(0.3)
        elm.Resistor().down().label('34 MΩ', loc='bot').toy(ALTO / 2)
        elm.Capacitor().down().label('15 µF', loc='bot').label(('+', '$v$', '−'), loc='top', color=AZUL).toy(0)
        corriente(d, (4.6, ALTO), 'right', '$i$')
        secundario(3.75, -1.0, 'la llave se cierra en la largada', fontsize=NOTA_PT)
        secundario(3.75, -1.7, 'y se abre en la llegada', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-7-83')


def problema_7_84(destinos: list[pathlib.Path]) -> None:
    """Una tensión constante V que se aplica en t = 0 a la bobina, modelada como 8 Ω en serie con 160 mH."""
    x = 7.5
    with dibujo() as d:
        _fuente_y_llave('$V$', '', x)
        elm.Line().down().at((x, ALTO)).length(0.3)
        elm.Resistor().down().label('8 Ω', loc='bot').toy(ALTO / 2)
        elm.Inductor().down().label('160 mH', loc='bot').toy(0)
        corriente(d, (4.6, ALTO), 'right', '$i$')
        _recuadro(x - 1.2, x + 3.0, -0.6, ALTO + 0.6, 'bobina')
        nodo((x - 1.2, ALTO), '', abierto=True)
        nodo((x - 1.2, 0), '', abierto=True)
    guardar(d, destinos, 'esquema-problema-7-84')


def problema_7_89(destinos: list[pathlib.Path]) -> None:
    """El diferenciador RL: un pulso v_i de duración T por el resistor de 200 kΩ, con la salida v_o en el inductor."""
    x = 7.0
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(0.5)
        elm.SourceSquare().up().label('$v_i$', loc='top')
        elm.Line().up().toy(ALTO)
        elm.Line().right().length(0.5)
        elm.Resistor().right().label('200 kΩ', loc='top')
        elm.Line().right().tox(x)
        elm.Line().down().length(0.5)
        elm.Inductor().down().label('$L$', loc='bot').label(('+', '$v_o$', '−'), loc='top', color=AZUL)
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(3.5, -1.0, 'pulso de duración $T = 10$ µs', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-7-89')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_7_83(destinos)
    problema_7_84(destinos)
    problema_7_89(destinos)


if __name__ == '__main__':
    main()
