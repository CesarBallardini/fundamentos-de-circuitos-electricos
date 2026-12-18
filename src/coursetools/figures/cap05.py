"""Esquemas propios del capítulo 5: los circuitos de los ejemplos originales con amplificadores operacionales.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap05 slides/img/cap05 docs/apuntes/img/cap05
"""

import pathlib
import sys
from typing import TYPE_CHECKING

from coursetools.figures.esquemas import AZUL, NOTA, corriente, dibujo, elm, guardar, nodo

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    import schemdraw


def no_inversor_carga(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 5.5: no inversor de ganancia 10 con una carga de 2 kΩ."""
    with dibujo() as d:
        op = elm.Opamp(leads=True).at((6, 0)).anchor('in1')
        # Entrada inversora: R1 a tierra hacia la izquierda y Rf por arriba hasta la salida.
        n = nodo(op.in1, '$v_n$', loc='bot', ofst=(-0.35, -0.1), fontsize=22)
        elm.Line().up().at(op.in1).length(2)
        elm.Resistor().right().tox(op.out[0] + 0.5).label('$R_f = 90$ kΩ')
        elm.Line().down().toy(op.out[1])
        elm.Line().right().at(op.out).tox(op.out[0] + 0.5)
        elm.Line().left().at(n.center).length(1)
        elm.Resistor().left().label('$R_1 = 10$ kΩ')
        elm.Line().down().length(1)
        elm.Ground()
        # Entrada no inversora: la fuente vi, con el + arriba, desde tierra.
        elm.Line().left().at(op.in2).length(1)
        elm.Line().down().length(0.5)
        fuente = elm.SourceV().down().reverse().label('$v_i = 0.5$ V', loc='bot')
        elm.Ground()
        # Salida y carga.
        nodo((op.out[0] + 0.5, op.out[1]), '$v_o$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((op.out[0] + 0.5, op.out[1])).length(1.5)
        elm.Line().down().length(0.5)
        carga = elm.Resistor().down().label('$R_L = 2$ kΩ', loc='bot')
        elm.Line().down().toy(fuente.end[1])
        elm.Ground()
        elm.Label().at((carga.center[0] + 1.3, carga.center[1] - 1.1)).label('carga', **NOTA)
        elm.Label().at((op.center[0], fuente.end[1] - 1.6)).label(
            'modelo del 741: $A = 2 \\times 10^5$, $R_i = 2$ MΩ, $R_o = 50$ Ω', **NOTA
        )
    guardar(d, destinos, 'esquema-no-inversor-carga')


def tension_residual(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 5.6: sumador de las tres tensiones de fase con cuatro resistores iguales."""
    with dibujo() as d:
        piso = 1.2
        barra_x = 8.5
        alturas = (7.6, 6, 4.4)
        for k, (fase, x, y) in enumerate(zip('abc', (0, 2, 4), alturas, strict=True), start=1):
            elm.SourceV().up().at((x, piso)).label(f'$v_{fase}$', loc='bot')
            elm.Line().up().toy(y)
            elm.Line().right().tox(barra_x - 3)
            nombre = f'$R_{k} = 10$ kΩ'
            elm.Resistor().right().tox(barra_x).label(nombre, loc='top', fontsize=18)
        elm.Line().right().at((0, piso)).tox(4)
        elm.Ground().at((2, piso))
        elm.Line().down().at((barra_x, alturas[0])).toy(alturas[2])
        # La barra de entrada llega a la entrada inversora (nodo a).
        a_x = barra_x + 0.8
        op = elm.Opamp(leads=True).right().at((a_x + 0.8, alturas[1])).anchor('in1')
        elm.Dot().at((barra_x, alturas[1]))
        elm.Line().right().at((barra_x, alturas[1])).tox(op.in1[0])
        nodo((a_x, alturas[1]), '$a$', loc='bot', ofst=(-0.2, -0.05), fontsize=22)
        elm.Line().left().at(op.in2).length(0.4)
        elm.Line().down().length(1)
        elm.Ground()
        # Retroalimentación Rf por arriba.
        salida_x = op.out[0] + 0.6
        elm.Line().up().at((a_x, alturas[1])).toy(alturas[0] + 1.6)
        elm.Resistor().right().tox(salida_x).label('$R_f = 10$ kΩ', fontsize=18)
        elm.Line().down().toy(op.out[1])
        elm.Line().right().at(op.out).tox(salida_x + 1.2)
        elm.Dot(open=True).label('al relé', loc='bot', **NOTA)
        nodo((salida_x, op.out[1]), '$v_o$', loc='bot', ofst=None, fontsize=22)
    guardar(d, destinos, 'esquema-tension-residual')


def shunt_con_modo_comun(
    d: schemdraw.Drawing, x: float, letra_nota: float = NOTA['fontsize']
) -> tuple[tuple[float, float], tuple[float, float]]:
    """El shunt de 0.75 mΩ con v2 abajo y v1 arriba, la corriente de 100 A y los 2 V de modo común en v1.

    Devuelve los puntos (x, 3) de v1 y (x, 0) de v2, de donde salen los conductores hacia el amplificador.
    letra_nota es el tamaño de las notas grises; un esquema ancho, que se muestra más chico, pide más.
    """
    v1, v2 = (x, 3), (x, 0)
    elm.Resistor().up().at(v2).to(v1).label('0.75 mΩ', loc='top', fontsize=18)
    elm.Label().at((x - 1.3, 0.8)).label('shunt', color=NOTA['color'], fontsize=letra_nota)
    # La corriente llega desde el circuito de cd por abajo y recorre el shunt hacia arriba.
    elm.Line().down().at(v2).length(2.4)
    elm.Dot(open=True).label('del circuito de cd', loc='bot', color=NOTA['color'], fontsize=letra_nota)
    corriente(d, (x, -1.9), 'up', '100 A', loc='bot')
    # Sale por v1 hacia el retorno, cuya caída deja a v1 a 2 V de la tierra de la electrónica.
    elm.Line().up().at(v1).length(1)
    elm.Line().left().length(3.5)
    elm.Line().down().toy(0.5)
    elm.SourceV().down().reverse().label('2 V', loc='top')
    elm.Ground()
    elm.Label().at((x - 1.75, 4.45)).label('caída en el retorno', color=NOTA['color'], fontsize=letra_nota)
    nodo(v1, '$v_1$', loc='right', ofst=(0.1, 0.35), fontsize=22)
    nodo(v2, '$v_2$', loc='right', ofst=(0.1, 0.35), fontsize=22)
    return v1, v2


def shunt_diferencial(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 5.7: shunt de 100 A / 75 mV, 2 V de modo común, restador."""
    with dibujo() as d:
        v1, v2 = shunt_con_modo_comun(d, 0)
        elm.Line().right().at(v1).length(1)
        elm.Resistor().right().label('$R_1 = 5$ kΩ', fontsize=18)
        va = (v1[0] + 4.6, v1[1])
        elm.Line().right().tox(va[0])
        op = elm.Opamp(leads=True).right().at((va[0] + 0.8, va[1])).anchor('in1')
        elm.Line().right().at(va).tox(op.in1[0])
        nodo(va, '$v_a$', loc='bot', ofst=(-0.25, -0.05), fontsize=22)
        salida_x = op.out[0] + 0.6
        elm.Line().up().at(va).length(2)
        elm.Resistor().right().tox(salida_x).label('$R_2 = 200$ kΩ', fontsize=18)
        elm.Line().down().toy(op.out[1])
        elm.Line().right().at(op.out).tox(salida_x + 1.2)
        elm.Dot(open=True)
        nodo((salida_x, op.out[1]), '$v_o$', loc='bot', ofst=None, fontsize=22)
        # v2 llega a la entrada no inversora por R3; R4 la une con tierra.
        elm.Line().right().at(v2).length(1)
        elm.Resistor().right().label('$R_3 = 5$ kΩ', fontsize=18)
        vb = (op.in2[0] - 0.8, v2[1])
        elm.Line().right().tox(vb[0])
        elm.Line().up().toy(op.in2[1])
        elm.Line().right().tox(op.in2[0])
        nodo(vb, '$v_b$', loc='right', ofst=(0.1, -0.3), fontsize=22)
        elm.Resistor().down().at(vb).label('$R_4 = 200$ kΩ', loc='bot', fontsize=18)
        elm.Ground()
    guardar(d, destinos, 'esquema-shunt-diferencial')


def inversor(
    d: schemdraw.Drawing,
    entrada: tuple[float, float],
    r_entrada: str,
    r_retro: str,
    salida_rotulo: str,
    etapa: str,
) -> tuple[float, float]:
    """Una etapa inversora que arranca en el punto entrada: resistor de entrada, amplificador y retroalimentación.

    Devuelve el punto de salida, ya con su nodo rotulado.
    """
    elm.Resistor().right().at(entrada).label(r_entrada, fontsize=18)
    n_x = entrada[0] + 3.6
    elm.Line().right().tox(n_x)
    op = elm.Opamp(leads=True).right().at((n_x + 0.8, entrada[1])).anchor('in1')
    elm.Line().right().at((n_x, entrada[1])).tox(op.in1[0])
    elm.Dot().at((n_x, entrada[1]))
    elm.Line().left().at(op.in2).length(0.4)
    elm.Line().down().length(0.8)
    elm.Ground()
    salida_x = op.out[0] + 0.6
    elm.Line().up().at((n_x, entrada[1])).length(2)
    elm.Resistor().right().tox(salida_x).label(r_retro, fontsize=18)
    elm.Line().down().toy(op.out[1])
    elm.Line().right().at(op.out).tox(salida_x + 1)
    elm.Dot(color=AZUL).at((salida_x, op.out[1])).label(
        salida_rotulo, loc='bot', ofst=(0.5, -0.05), color=AZUL, fontsize=18
    )
    elm.Label().at((op.center[0] + 0.3, op.center[1] - 1.9)).label(etapa, **NOTA)
    return (salida_x + 1, op.out[1])


def cadena_rele(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 5.8: transformador auxiliar, resistor de carga y dos inversores en cascada."""
    with dibujo() as d:
        alto = 3
        elm.SourceI().up().at((0, 0)).label('7.071 mA\n(pico)', loc='top', ofst=0.35, fontsize=18)
        elm.Line().right().length(2.5)
        vb = (2.5, alto)
        elm.Resistor().down().label('$R_b = 100$ Ω', loc='bot', fontsize=18)
        elm.Line().left().tox(0)
        elm.Ground().at((1.25, 0))
        elm.Label().at((-0.2, -1.2)).label('transformador auxiliar', **NOTA)
        elm.Label().at((3.6, -1.2)).label('carga', **NOTA)
        nodo(vb, '$v_b$', loc='top', ofst=None, fontsize=22)
        elm.Line().right().at(vb).length(0.8)
        fin1 = inversor(
            d,
            (3.3, alto),
            '$R_1 = 20$ kΩ',
            '$R_f = 10$ kΩ',
            'protección',
            'etapa 1',
        )
        fin2 = inversor(d, fin1, '10 kΩ', '200 kΩ', 'medición', 'etapa 2')
        elm.Dot(open=True).at(fin2)
        elm.Label().at((fin1[0], -1.2)).label('amplificadores alimentados con ±12 V, lineales hasta ±10 V', **NOTA)
    guardar(d, destinos, 'esquema-cadena-rele')


def shunt_ai(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 5.10: el mismo shunt medido con un amplificador de instrumentación."""
    with dibujo() as d:
        # El esquema es ancho y se muestra chico en el mazo: las notas van a 18 pt para medir 16 px en el portátil.
        letra_nota = 18
        v1, v2 = shunt_con_modo_comun(d, 0, letra_nota)
        letra_r = 18  # tamaño de los rótulos de los resistores
        xj = 6.2  # columna de RG y de las uniones con los resistores R de la primera etapa
        # Conductores: 50 Ω del lado de v1 hasta la entrada + del amplificador 1, 20 Ω del lado de v2 hasta el 2.
        a1 = elm.Opamp(leads=True).right().flip().at((xj + 0.8, 6)).anchor('in2')
        elm.Line().right().at(v1).length(2.6)
        elm.Line().up().toy(a1.in2[1])
        elm.Resistor().right().label('50 Ω', fontsize=letra_r)
        elm.Line().right().tox(a1.in2[0])
        a2 = elm.Opamp(leads=True).right().at((xj + 0.8, -3)).anchor('in2')
        elm.Line().right().at(v2).length(2.6)
        elm.Line().down().toy(a2.in2[1])
        elm.Resistor().right().label('20 Ω', loc='bot', fontsize=letra_r)
        elm.Line().right().tox(a2.in2[0])
        elm.Label().at((3.9, 1.5)).label('conductores', color=NOTA['color'], fontsize=letra_nota)
        # Primera etapa: R de cada salida a su entrada inversora y RG entre las dos entradas inversoras.
        salida_x = a1.out[0] + 0.6
        j1, j2 = (xj, 3.5), (xj, -0.5)
        elm.Line().left().at(a1.in1).tox(xj)
        elm.Line().down().toy(j1[1])
        elm.Resistor().right().at(j1).tox(salida_x).label('$R$', loc='bot', fontsize=letra_r)
        elm.Line().up().toy(a1.out[1])
        elm.Line().left().tox(a1.out[0])
        elm.Line().left().at(a2.in1).tox(xj)
        elm.Line().up().toy(j2[1])
        elm.Resistor().right().at(j2).tox(salida_x).label('$R$', fontsize=letra_r)
        elm.Line().down().toy(a2.out[1])
        elm.Line().left().tox(a2.out[0])
        elm.Dot().at(j1)
        elm.Dot().at(j2)
        elm.Resistor().down().at(j1).label('$R_G = 1282$ Ω', loc='bot', fontsize=letra_r)
        elm.Line().down().toy(j2[1])
        # Etapa final: restador de cuatro resistores R.
        vo1, vo2 = (salida_x, a1.out[1]), (salida_x, a2.out[1])
        nodo(vo1, '$v_{o1}$', loc='top', ofst=None, fontsize=22)
        nodo(vo2, '$v_{o2}$', loc='bot', ofst=None, fontsize=22)
        a3 = elm.Opamp(leads=True).right().at((salida_x + 5.4, 2)).anchor('in1')
        elm.Line().right().at(vo1).length(0.8)
        elm.Line().down().toy(a3.in1[1])
        elm.Resistor().right().label('$R$', fontsize=letra_r)
        elm.Line().right().tox(a3.in1[0])
        va3 = (a3.in1[0] - 0.6, a3.in1[1])
        elm.Dot().at(va3)
        salida3_x = a3.out[0] + 0.6
        elm.Line().up().at(va3).length(1.5)
        elm.Resistor().right().tox(salida3_x).label('$R$', fontsize=letra_r)
        elm.Line().down().toy(a3.out[1])
        elm.Line().right().at(a3.out).tox(salida3_x + 1)
        elm.Dot(open=True)
        nodo((salida3_x, a3.out[1]), '$v_o$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at(vo2).length(0.8)
        elm.Line().up().toy(0)
        elm.Resistor().right().label('$R$', loc='bot', fontsize=letra_r)
        vb3 = (va3[0], 0)
        elm.Line().right().tox(vb3[0])
        elm.Line().up().toy(a3.in2[1])
        elm.Line().right().tox(a3.in2[0])
        elm.Dot().at(vb3)
        elm.Resistor().down().at(vb3).label('$R$', loc='bot', fontsize=letra_r)
        elm.Ground()
        for op, numero in ((a1, '1'), (a2, '2'), (a3, '3')):
            elm.Label().at((op.center[0] - 0.25, op.center[1])).label(numero, color=NOTA['color'], fontsize=letra_nota)
        nota_r = '$R = 25$ kΩ, resistores internos del AI'
        elm.Label().at((salida_x + 2, -4.6)).label(nota_r, color=NOTA['color'], fontsize=letra_nota)
    guardar(d, destinos, 'esquema-shunt-ai')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    no_inversor_carga(destinos)
    tension_residual(destinos)
    shunt_diferencial(destinos)
    cadena_rele(destinos)
    shunt_ai(destinos)


if __name__ == '__main__':
    main()
