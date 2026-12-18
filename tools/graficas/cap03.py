"""Esquemas propios del capítulo 3: superlazo de tres lazos, red de tres barras, escalera y amplificador con R_E.

Uso: uv run --frozen --group graficas python -X utf8 -I tools/graficas/cap03.py slides/img/cap03 docs/apuntes/img/cap03
"""

import pathlib
import sys

# python -I no agrega la carpeta del script a sys.path; el estilo común vive junto a este archivo.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from esquemas import AZUL, corriente, dibujo, elm, guardar, lazo, nodo, secundario, tierra  # noqa: E402

NODO = {'color': AZUL, 'fontsize': 24}


def superlazo_tres_lazos(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 3.5: 36 V, fuente de 2 A compartida por los lazos 1 y 2, y tres resistores."""
    alto = 4.5
    xa, xb, xc, xd = 0, 5, 10, 15
    with dibujo() as d:
        # Línea inferior (nodo 0) y tierra.
        elm.Line().right().at((xa, 0)).tox(xd)
        tierra((xc + xd) / 2, 0)

        # Ramas verticales: fuente de 36 V (+ en a), fuente de 2 A hacia b, 6 Ω y 8 Ω.
        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceV().up().label('36 V', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().up().at((xb, 0)).length(0.75)
        elm.SourceI().up().label('2 A', loc='bot')
        elm.Line().up().toy(alto)
        for x, valor in ((xc, '$6\\,\\Omega$'), (xd, '$8\\,\\Omega$')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.Resistor().down().label(valor, loc='bot')
            elm.Line().down().toy(0)

        # Fila superior: a, b, c, d con los resistores de 2, 4 y 4 Ω.
        for x0, x1, valor in ((xa, xb, '$2\\,\\Omega$'), (xb, xc, '$4\\,\\Omega$'), (xc, xd, '$4\\,\\Omega$')):
            elm.Line().right().at((x0, alto)).length(1)
            elm.Resistor().right().label(valor)
            elm.Line().right().tox(x1)
        for x, nombre in ((xa, '$a$'), (xb, '$b$'), (xc, '$c$'), (xd, '$d$')):
            nodo((x, alto), nombre, ofst=None)

        # Corrientes de lazo horarias.
        for x0, x1, nombre in ((xa, xb, '$i_1$'), (xb, xc, '$i_2$'), (xc, xd, '$i_3$')):
            lazo((x0 + x1) / 2 + 0.4, alto / 2, nombre)
    guardar(d, destinos, 'esquema-superlazo-tres-lazos')


def barra(x: float, y: float, numero: str) -> None:
    """Una barra: punto azul con su número arriba y a la derecha, entre los conductores que llegan."""
    elm.Dot(color=AZUL).at((x, y))
    elm.Label().at((x + 0.45, y + 0.5)).label(numero, **NODO)


def red_tres_barras(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 3.6: tres barras, tres líneas, Norton en la barra 1 y 2 A en la barra 3."""
    x0, x1, x2, x3, x4 = 0, 3.5, 9.5, 15.5, 19
    arriba, piso = 3, -5
    with dibujo() as d:
        # Líneas 1-2 y 2-3 a la altura de las barras; la 1-3 pasa por arriba.
        for xa, xb, valor in ((x1, x2, '$2\\,\\Omega$'), (x2, x3, '$5\\,\\Omega$')):
            elm.Line().right().at((xa, 0)).length(1.5)
            elm.Resistor().right().label(valor)
            elm.Line().right().tox(xb)
        elm.Line().up().at((x1, 0)).toy(arriba)
        elm.Line().right().length(3)
        elm.Resistor().right().label('$4\\,\\Omega$')
        elm.Line().right().tox(x3)
        elm.Line().down().toy(0)
        secundario((x1 + x3) / 2, arriba + 1.3, 'líneas')

        # Tierra común, el nodo 0.
        elm.Line().right().at((x0, piso)).tox(x4)
        tierra((x2 + x3) / 2, piso)

        # Generador de la barra 1: equivalente de Norton, 10 A en paralelo con 20 Ω.
        elm.Line().left().at((x1, 0)).tox(x0)
        elm.Line().down().length(1)
        elm.SourceI().down().reverse().label('10 A', loc='bot')
        elm.Line().down().toy(piso)
        elm.Line().down().at((x1, 0)).length(1)
        elm.Resistor().down().label('$20\\,\\Omega$', loc='bot')
        elm.Line().down().toy(piso)
        secundario((x0 + x1) / 2, piso - 0.8, 'generador')

        # Cargas de las barras 2 y 3 y el generador chico de 2 A en la barra 3.
        for x, valor in ((x2, '$10\\,\\Omega$'), (x3, '$5\\,\\Omega$')):
            elm.Line().down().at((x, 0)).length(1)
            elm.Resistor().down().label(valor, loc='bot')
            elm.Line().down().toy(piso)
            secundario(x + 1.4, -2.5 - 1.2, 'carga')
        elm.Line().right().at((x3, 0)).tox(x4)
        elm.Line().down().length(1)
        elm.SourceI().down().reverse().label('2 A', loc='bot')
        elm.Line().down().toy(piso)
        secundario(x4, piso - 0.8, 'generador')

        for x, numero in ((x1, '1'), (x2, '2'), (x3, '3')):
            barra(x, 0, numero)
    guardar(d, destinos, 'esquema-red-tres-barras')


def escalera(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 3.7: 30 V, 2 Ω, 4 Ω, 8 Ω y el paralelo de 6 Ω y 12 Ω."""
    alto = 4.5
    xa, x1, x2, x3 = 0, 5, 10, 14
    with dibujo() as d:
        elm.Line().right().at((xa, 0)).tox(x3)
        tierra((xa + x1) / 2, 0)

        elm.Line().up().at((xa, 0)).length(0.75)
        elm.SourceV().up().label('30 V', loc='top')
        elm.Line().up().toy(alto)
        for xi, xf, valor in ((xa, x1, '$2\\,\\Omega$'), (x1, x2, '$8\\,\\Omega$')):
            elm.Line().right().at((xi, alto)).length(1)
            elm.Resistor().right().label(valor)
            elm.Line().right().tox(xf)
        elm.Line().right().at((x2, alto)).tox(x3)
        for x, valor in ((x1, '$4\\,\\Omega$'), (x2, '$6\\,\\Omega$'), (x3, '$12\\,\\Omega$')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.Resistor().down().label(valor, loc='bot')
            elm.Line().down().toy(0)

        nodo((xa, alto), '$a$', ofst=None)
        nodo((x1, alto), '1', ofst=None)
        nodo((x2, alto), '2', ofst=None)
        for xi, xf, nombre in ((xa, x1, '$i_1$'), (x1, x2, '$i_2$'), (x2, x3, '$i_3$')):
            lazo((xi + xf) / 2 + 0.4, alto / 2, nombre)
    guardar(d, destinos, 'esquema-escalera')


def amplificador_resistor_emisor(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 3.9: npn con V_BB, R_B, R_E, R_C y V_CC, con β = 100 y V_BE = 0.7 V."""
    with dibujo() as d:
        q = elm.BjtNpn(circle=True).scale(1.4).at((6, 0)).anchor('base')
        # Entrada: V_BB (+ en s) y R_B hasta la base.
        piso = q.emitter[1] - 5
        elm.Line().left().at(q.base).length(1)
        elm.Resistor().left().label('$R_B = 100\\,\\text{k}\\Omega$', loc='top')
        s = elm.Line().left().length(0.5)
        elm.Line().down().toy(piso + 3.75)
        elm.SourceV().down().reverse().label('$V_{BB} = 5\\,\\text{V}$', loc='bot')
        elm.Line().down().toy(piso)
        xs = s.end[0]

        # Emisor: R_E a tierra.
        elm.Line().down().at(q.emitter).length(1)
        elm.Resistor().down().label('$R_E = 1\\,\\text{k}\\Omega$', loc='bot')
        elm.Line().down().toy(piso)

        # Colector: R_C hasta x y la fuente V_CC (+ en x) a tierra.
        elm.Line().up().at(q.collector).length(1)
        elm.Resistor().up().label('$R_C = 2\\,\\text{k}\\Omega$', loc='bot')
        x = elm.Line().up().length(0.5)
        xx = q.collector[0] + 4
        elm.Line().right().tox(xx)
        elm.Line().down().length(1)
        elm.SourceV().down().reverse().label('$V_{CC} = 12\\,\\text{V}$', loc='bot')
        elm.Line().down().toy(piso)

        elm.Line().right().at((xs, piso)).tox(xx)
        tierra(q.emitter[0], piso)

        nodo((xs, s.end[1]), '$s$', loc='left', ofst=None)
        nodo(x.end, '$x$', loc='top', ofst=None)
        elm.Label().at((q.base[0] - 0.1, q.base[1] + 0.5)).label('B', color=AZUL)
        elm.Label().at((q.collector[0] + 0.5, q.collector[1])).label('C', color=AZUL)
        elm.Label().at((q.emitter[0] + 0.5, q.emitter[1])).label('E', color=AZUL)
        corriente(d, (q.base[0] - 1, q.base[1]), 'right', '$I_B$', loc='bot')
        corriente(d, (q.collector[0], q.collector[1] + 0.9), 'down', '$I_C$')
        corriente(d, (q.emitter[0], q.emitter[1] - 0.1), 'down', '$I_E$')
        secundario(q.center[0] + 2.2, q.center[1] - 0.3, '$\\beta = 100$')
        secundario(q.center[0] + 2.2, q.center[1] - 1.0, '$V_{BE} = 0.7\\,\\text{V}$')
    guardar(d, destinos, 'esquema-amplificador-resistor-emisor')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    superlazo_tres_lazos(destinos)
    red_tres_barras(destinos)
    escalera(destinos)
    amplificador_resistor_emisor(destinos)


if __name__ == '__main__':
    main()
