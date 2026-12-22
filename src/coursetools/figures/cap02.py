"""Esquemas propios del capítulo 2: la convención pasiva, la red de tres barras y el lazo con una fuente dependiente.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap02 slides/img/cap02 docs/apuntes/img/cap02
"""

import pathlib
import sys
from typing import TYPE_CHECKING

from coursetools.figures.esquemas import AZUL, TEXTO_2, corriente, dibujo, elm, guardar, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    import schemdraw

MAS_V_MENOS = ('+', '$v$', '−')


def resistor_suelto(d: schemdraw.Drawing, x: float, entra_por_arriba: bool) -> None:
    """Un resistor vertical con terminales abiertos, su tensión v y la flecha de i entrando por arriba o por abajo."""
    elm.Dot(open=True).at((x, 0))
    elm.Line().down().length(1.5)
    elm.Resistor().down().label('$R$', loc='bot').label(MAS_V_MENOS, loc='top', color=AZUL)
    elm.Line().down().length(1.5)
    elm.Dot(open=True)
    if entra_por_arriba:
        corriente(d, (x, -0.3), 'down', loc='bot')
    else:
        corriente(d, (x, -5.7), 'up', loc='top')


def convencion_pasiva(destinos: list[pathlib.Path]) -> None:
    """a) i entra por el +: v = iR; b) i entra por el −: v = −iR; c) una batería que alimenta un resistor."""
    with dibujo() as d:
        for x, arriba, titulo, ley in (
            (0, True, 'a) $i$ entra por el +', '$v = iR$'),
            (7, False, 'b) $i$ entra por el −', '$v = -iR$'),
        ):
            resistor_suelto(d, x, arriba)
            elm.Label().at((x, 1.2)).label(titulo)
            elm.Label().at((x, -7.4)).label(ley, fontsize=24)

        # c) Batería con el + arriba: la corriente sale por el + y entra al resistor por su +.
        x0, x1 = 14, 19
        elm.Battery().up().at((x0, -6)).reverse().label('$V_s$', loc='bot').label(('−', '', '+'), loc='top')
        elm.Line().up().toy(0)
        elm.Line().right().tox(x1)
        corriente(d, (x0 + 1.6, 0), 'right')
        elm.Line().down().length(1.5)
        elm.Resistor().down().label('$R$', loc='bot').label(MAS_V_MENOS, loc='top', color=AZUL)
        elm.Line().down().toy(-6)
        elm.Line().left().tox(x0)
        elm.Label().at(((x0 + x1) / 2, 1.2)).label('c) con una batería')
        elm.Label().at(((x0 + x1) / 2, -7.4)).label('$v = V_s,\\quad i = V_s/R$', fontsize=24)
    guardar(d, destinos, 'esquema-convencion-pasiva')


def red_tres_barras(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.3: generador en la barra 1, tres líneas y cargas en las barras 2 y 3."""
    numero = {'loc': 'bot', 'color': AZUL, 'fontsize': 24, 'ofst': (0.35, 0.1)}
    with dibujo() as d:
        b1 = elm.Dot(color=AZUL).at((0, 0)).label('1', **numero)
        elm.Resistor().right().label('$R_{12}$')
        b2 = elm.Dot(color=AZUL).label('2', **numero)
        elm.Resistor().right().label('$R_{23}$')
        b3 = elm.Dot(color=AZUL).label('3', **numero)

        # La línea 1-3 pasa por arriba.
        elm.Line().up().at(b1.center).length(2)
        elm.Resistor().right().tox(b3.center).label('$R_{13}$')
        elm.Line().down().toy(b3.center)
        elm.Label().at((3, 1.1)).label('líneas', color=TEXTO_2, fontsize=16)

        # Tierra, el nodo 0, a 4 unidades por debajo de las barras.
        piso = -4.5
        elm.Line().right().at((0, piso)).tox(b3.center)
        elm.Ground().at((1.5, piso))
        elm.Label().at((2.1, piso - 0.7)).label('0', color=AZUL, fontsize=24)

        # Generador entre tierra y la barra 1 (el + arriba); cargas entre las barras 2 y 3 y tierra.
        elm.Line().up().at((0, piso)).length(0.75)
        fuente = elm.SourceV().up().label('$V_s$', loc='top')
        elm.Label().at((fuente.center[0] - 1.3, fuente.center[1] - 0.7)).label('generador', color=TEXTO_2, fontsize=16)
        elm.Line().up().toy(b1.center)
        for barra, nombre in ((b2, '$R_2$'), (b3, '$R_3$')):
            elm.Line().down().at(barra.center).length(0.75)
            carga = elm.Resistor().down().label(nombre, loc='bot')
            elm.Label().at((carga.center[0] + 0.9, carga.center[1] - 0.7)).label('carga', color=TEXTO_2, fontsize=16)
            elm.Line().down().toy(piso)
    guardar(d, destinos, 'esquema-red-tres-barras')


def lazo_fuente_dependiente(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.4: un lazo con 18 V, R1, una fuente 4i controlada por corriente y R2."""
    with dibujo() as d:
        elm.SourceV().up().at((0, 0)).label('18 V', loc='top')
        elm.Line().right().length(2)
        corriente(d, (0.5, 3), 'right')
        elm.Resistor().right().label('$R_1 = 2\\,\\Omega$').label(('+', '', '−'), loc='bot', color=AZUL)
        elm.Line().right().length(2)
        elm.SourceControlledV().down().reverse().label('$4i$ (V)', loc='top')
        elm.Line().left().length(2)
        elm.Resistor().left().label('$R_2 = 3\\,\\Omega$', loc='bot').label(('+', '', '−'), loc='top', color=AZUL)
        elm.Line().left().length(2)
    guardar(d, destinos, 'esquema-lazo-fuente-dependiente')


def calentador_cable(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.2: un calentador de 1500 W alimentado por un alargue de dos conductores."""
    with dibujo() as d:
        elm.SourceV().up().at((0, 0)).label('220 V', loc='top')
        elm.Line().right().length(1.5)
        corriente(d, (0.4, 3), 'right')
        elm.Resistor().right().label('$R_c/2$')
        elm.Line().right().length(1.5)
        elm.Resistor().down().label('$R$', loc='bot')
        elm.Line().left().length(1.5)
        elm.Resistor().left().label('$R_c/2$', loc='bot')
        elm.Line().left().length(1.5)
        secundario(3, 4.6, 'alargue de cobre, 1.5 mm²')
        secundario(3, 2.3, 'ida, 25 m')
        secundario(3, 0.7, 'vuelta, 25 m')
        secundario(8.6, 1.85, 'calentador')
        secundario(8.6, 1.15, '1500 W, 220 V')
    guardar(d, destinos, 'esquema-calentador-cable')


def red_escalera(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.6: fuente de 30 V y la escalera R1, R2, R3, R4 con los nodos 1, a y b."""
    with dibujo() as d:
        piso = 0
        elm.SourceV().up().at((0, piso)).label('30 V', loc='top')
        elm.Line().up().length(1.2)
        n1 = nodo(d.here, '1', loc='bot', ofst=(-0.35, 0.1))
        elm.Line().right().length(1)
        corriente(d, (0.3, 4.2), 'right')
        elm.Resistor().right().label('$R_1 = 4$ Ω')
        elm.Line().right().length(1)
        na = nodo(d.here, '$a$', loc='bot', ofst=(0.35, 0.1))
        elm.Line().right().length(1.5)
        corriente(d, (na.center[0] + 0.3, 4.2), 'right', '$i_{R_3}$')
        elm.Resistor().right().label('$R_3 = 2$ Ω')
        elm.Line().right().length(1)
        nb = nodo(d.here, '$b$', loc='bot', ofst=(0.35, 0.1))
        for nodo_x, nombre, rotulo in ((na, '$R_2 = 12$ Ω', '$i_{R_2}$'), (nb, '$R_4 = 4$ Ω', None)):
            elm.Line().down().at(nodo_x.center).length(1.2)
            elm.Resistor().down().label(nombre, loc='bot')
            if rotulo:
                corriente(d, (nodo_x.center[0], nodo_x.center[1] - 0.25), 'down', rotulo, loc='top')
            elm.Line().down().toy(piso)
        elm.Line().left().at((nb.center[0], piso)).tox(n1.center[0])
        elm.Ground().at((na.center[0] / 2, piso))
    guardar(d, destinos, 'esquema-red-escalera')


def puente_delta(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.7: fuente de 100 V entre a y b y un puente con la delta a-c-d."""
    a, c, dd, b = (5, 6), (1.5, 3), (8.5, 3), (5, 0)
    with dibujo() as d:
        # Los rótulos de los cuatro lados van por fuera del rombo; el de R_cd, sobre el resistor que cruza.
        elm.Resistor().endpoints(a, c).label('$R_{ac} = 20$ Ω')
        elm.Resistor().endpoints(a, dd).label('$R_{ad} = 50$ Ω')
        elm.Resistor().endpoints(c, b).label('$R_{cb} = 14$ Ω', loc='bot')
        elm.Resistor().endpoints(dd, b).label('$R_{db} = 5$ Ω', loc='bot')
        elm.Resistor().endpoints(c, dd).label('$R_{cd} = 30$ Ω')
        corriente(d, (c[0] + 0.9, c[1]), 'right', '$i_{cd}$')
        nodo(a, '$a$', ofst=(0, 0.1), loc='top')
        nodo(c, '$c$', ofst=(-0.4, 0), loc='left')
        nodo(dd, '$d$', ofst=(0.4, 0), loc='right')
        nodo(b, '$b$', ofst=(0, -0.1), loc='bottom')

        # La fuente, con el + hacia a, a la izquierda del puente.
        x0 = -2
        elm.Line().left().at(b).tox(x0)
        elm.Line().up().length(1.5)
        elm.SourceV().up().label('100 V', loc='top')
        elm.Line().up().toy(a[1])
        corriente(d, (x0 + 0.4, a[1]), 'right')
        elm.Line().right().tox(a[0])
    guardar(d, destinos, 'esquema-puente-delta')


def alimentador(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 2.8: diez lámparas en paralelo al final de un alimentador de 1 Ω."""
    with dibujo() as d:
        elm.SourceV().up().at((0, 0)).label('220 V', loc='top')
        elm.Line().right().length(1)
        corriente(d, (0.3, 3), 'right', '$I$')
        elm.Resistor().right().label('1 Ω')
        secundario(2.5, 4.5, 'alimentador (ida y vuelta)')
        elm.Line().right().length(1.5)

        # Tres de las diez lámparas, cada una un resistor R_L, y puntos suspensivos por las demás.
        xs = (5.5, 7.5, 10.5)
        elm.Line().right().tox(xs[-1])
        for x in xs:
            lampara = elm.Resistor().down().at((x, 3)).label('$R_L$', loc='bot')
            if x == xs[0]:
                lampara.label(('+', '$V_L$', '−'), loc='top', color=AZUL)
        elm.Label().at((9.3, 1.5)).label('$\\cdots$', fontsize=24)
        elm.Line().left().at((xs[-1], 0)).tox(0)
        secundario(8, -0.7, '10 lámparas de 100 W, 220 V')
    guardar(d, destinos, 'esquema-alimentador')


def fuente_senoidal_resistor(destinos: list[pathlib.Path], nombre: str, fuente: str, resistor: str) -> None:
    """Una fuente senoidal (+ arriba) conectada a un resistor; i baja por el resistor y entra por el + de v."""
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1)
        elm.SourceSin().up().label(fuente, loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(5)
        elm.Line().right().length(4)
        elm.Line().down().length(1)
        elm.Resistor().down().label(resistor, loc='bot', ofst=0.3).label(MAS_V_MENOS, loc='top', color=AZUL)
        corriente(d, (4, 4.8), 'down', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
    guardar(d, destinos, nombre)


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    convencion_pasiva(destinos)
    red_tres_barras(destinos)
    lazo_fuente_dependiente(destinos)
    calentador_cable(destinos)
    red_escalera(destinos)
    puente_delta(destinos)
    alimentador(destinos)
    fuente_senoidal_resistor(destinos, 'esquema-fuente-senoidal-5k', '$v = 20\\,\\mathrm{sen}\\,\\pi t$ V', '5 kΩ')
    fuente_senoidal_resistor(destinos, 'esquema-fuente-coseno-r', '$v = 10\\cos t$ V', '$R$')


if __name__ == '__main__':
    main()
