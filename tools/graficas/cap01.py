"""Esquemas propios del capítulo 1: el calefactor conectado a la red y cuatro elementos en paralelo entre a y b.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap01.py slides/img/cap01 docs/apuntes/img/cap01
"""

import pathlib
import sys

# python -I no agrega la carpeta del script a sys.path; el estilo común vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from esquemas import AZUL, TEXTO_2, corriente, dibujo, elm, guardar  # noqa: E402

NODO = {'color': AZUL, 'fontsize': 24}


def calefactor_red(destinos: list[pathlib.Path]) -> None:
    """El ejemplo de la sección 1.5: la red de 50 Hz alimenta un calefactor; i entra por el + del calefactor."""
    x1, alto = 6, 6
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        red = elm.SourceSin().up().label('$v = 300\\cos(100\\pi t)$ V', loc='top').label(('−', '', '+'), loc='bot')
        elm.Label().at((red.center[0] - 3.2, red.center[1] - 1.1)).label('red de 50 Hz', color=TEXTO_2, fontsize=16)
        elm.Line().up().toy(alto)
        elm.Line().right().tox(x1)
        corriente(d, (1.2, alto), 'right', '$i = 4\\cos(100\\pi t)$ A')
        elm.Line().down().length(1.5)
        carga = elm.Resistor().down().label(('+', '$v$', '−'), loc='bot', color=AZUL)
        elm.Label().at((carga.center[0] - 1.9, carga.center[1])).label('calefactor', color=TEXTO_2, fontsize=16)
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
    guardar(d, destinos, 'esquema-calefactor-red')


def fuente_que_absorbe(destinos: list[pathlib.Path]) -> None:
    """El ejemplo de la sección 1.6: cuatro elementos entre los nodos a y b, todos con v_ab = 10 V (+ en a)."""
    paso, alto = 4.5, 6
    xs = [paso * k for k in range(4)]
    with dibujo() as d:
        elm.Line().right().at((0, alto)).tox(xs[-1])
        elm.Line().right().at((0, 0)).tox(xs[-1])
        xa = (xs[1] + xs[2]) / 2
        elm.Dot(color=AZUL).at((xa, alto)).label('$a$', loc='top', **NODO)
        elm.Dot(color=AZUL).at((xa, 0)).label('$b$', loc='bot', **NODO)
        for x in xs[1:3]:
            elm.Dot().at((x, alto))
            elm.Dot().at((x, 0))

        # Cada rama sube de b hacia a: la flecha de las fuentes de corriente y el + de la de tensión quedan en a.
        ramas = (
            (elm.SourceI, '6 A', None),
            (elm.Resistor, ('−', '$v_{ab}$', '+'), AZUL),
            (elm.SourceControlledI, '$0.5\\,i_x$', None),
            (elm.SourceV, '10 V', None),
        )
        for numero, (x, (simbolo, rotulo, color)) in enumerate(zip(xs, ramas, strict=True), start=1):
            elm.Line().up().at((x, 0)).length(1.5)
            simbolo().up().label(rotulo, loc='bot', color=color)
            elm.Line().up().toy(alto)
            elm.Label().at((x - 0.75, 3)).label(str(numero), color=TEXTO_2, fontsize=16)
        corriente(d, (xs[1], alto - 0.2), 'down', '$i_x = 4$ A', loc='bot')
    guardar(d, destinos, 'esquema-fuente-que-absorbe')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    calefactor_red(destinos)
    fuente_que_absorbe(destinos)


if __name__ == '__main__':
    main()
