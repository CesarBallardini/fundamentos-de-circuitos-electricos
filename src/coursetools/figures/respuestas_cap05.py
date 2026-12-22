"""Esquemas propios de las respuestas del capítulo 5: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap05 docs/respuestas/img/cap05
"""

import pathlib
import sys
from typing import TYPE_CHECKING

from coursetools.figures.esquemas import dibujo, elm, guardar, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Sequence

NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes
LETRA_R = 18  # los rótulos de los resistores
SEPARACION = 1.8  # distancia vertical entre las entradas de un sumador


def _entrada(punto: tuple[float, float], nombre: str) -> None:
    """Un borne de entrada abierto en punto, con su nombre a la izquierda."""
    nodo(punto, nombre, loc='left', ofst=(-0.1, 0), fontsize=22, abierto=True)


def _sumador(
    entradas: Sequence[tuple[str | None, str]],
    r_retro: str,
    x0: float = 0.0,
    y0: float = 0.0,
    n: str = '$n$',
    borne: bool = True,
) -> tuple[elm.Element, tuple[float, float]]:
    """Un sumador inversor: cada entrada (nombre, resistor) llega por su resistor a la entrada inversora.

    Las entradas van de arriba hacia abajo desde (x0, y0); la primera queda a la altura de la entrada inversora.
    Una entrada sin nombre (None) no lleva borne: la alimenta otro conductor del dibujo. n rotula la entrada
    inversora; borne=False deja la salida sin borne, para seguir el conductor hacia otra etapa.
    Devuelve el amplificador y el punto de salida.
    """
    barra_x = x0 + 4.4
    for k, (nombre, resistor) in enumerate(entradas):
        y = y0 - k * SEPARACION
        if nombre is not None:
            _entrada((x0, y), nombre)
        elm.Line().right().at((x0, y)).length(0.4)
        elm.Resistor().right().label(resistor, fontsize=LETRA_R)
        elm.Line().right().tox(barra_x)
        if 0 < k < len(entradas) - 1:
            elm.Dot().at((barra_x, y))
    if len(entradas) > 1:
        elm.Line().down().at((barra_x, y0)).toy(y0 - (len(entradas) - 1) * SEPARACION)
        elm.Dot().at((barra_x, y0))
    n_x = barra_x + 0.8
    op = elm.Opamp(leads=True).right().at((n_x + 0.8, y0)).anchor('in1')
    elm.Line().right().at((barra_x, y0)).tox(op.in1[0])
    nodo((n_x, y0), n, loc='bot', ofst=(-0.3, -0.05), fontsize=22)
    elm.Line().left().at(op.in2).length(0.4)
    elm.Line().down().length(0.8)
    elm.Ground()
    salida_x = op.out[0] + 0.6
    elm.Line().up().at((n_x, y0)).length(2)
    elm.Resistor().right().tox(salida_x).label(r_retro, fontsize=LETRA_R)
    elm.Line().down().toy(op.out[1])
    elm.Line().right().at(op.out).tox(salida_x + 1)
    if borne:
        elm.Dot(open=True)
    salida = (float(salida_x), float(op.out[1]))
    return op, salida


def _no_inversor(r_entrada: str, r_retro: str, borne: str | None) -> tuple[tuple[float, float], tuple[float, float]]:
    """Un amplificador con r_retro de la salida a la entrada inversora y r_entrada en esa misma entrada.

    Sin borne, r_entrada va a tierra (no inversor); con borne, r_entrada llega desde ese borne de entrada.
    La entrada no inversora queda libre para que el dibujo la alimente.
    Devuelve el punto de salida y el extremo de la entrada no inversora.
    """
    op = elm.Opamp(leads=True).right().at((5.2, 0)).anchor('in1')
    n = (op.in1[0] - 0.8, 0.0)
    nodo(n, '$n$', loc='bot', ofst=(-0.3, -0.05), fontsize=22)
    elm.Line().right().at(n).tox(op.in1[0])
    salida_x = op.out[0] + 0.6
    elm.Line().up().at(n).length(2)
    elm.Resistor().right().tox(salida_x).label(r_retro, fontsize=LETRA_R)
    elm.Line().down().toy(op.out[1])
    elm.Line().right().at(op.out).tox(salida_x + 1)
    elm.Dot(open=True)
    if borne is None:
        elm.Line().left().at(n).length(0.4)
        elm.Resistor().left().label(r_entrada, fontsize=LETRA_R)
        elm.Line().down().length(0.8)
        elm.Ground()
    else:
        _entrada((0, 0), borne)
        elm.Line().right().at((0, 0)).length(0.4)
        elm.Resistor().right().label(r_entrada, fontsize=LETRA_R)
        elm.Line().right().tox(n[0])
    return (salida_x, op.out[1]), (op.in2[0], op.in2[1])


def _diferencia(r1: str, r2: str, r3: str, r4: str) -> tuple[float, float]:
    """Un amplificador de diferencia: v1 por r1 a la entrada inversora (r2 a la salida), v2 por r3 a la no inversora.

    r4 va de la entrada no inversora a tierra. Devuelve el punto de salida.
    """
    salida, in2 = _no_inversor(r1, r2, '$v_1$')
    p = (in2[0] - 0.4, in2[1] - 1.2)
    elm.Line().left().at(in2).length(0.4)
    elm.Line().down().toy(p[1])
    _entrada((0, p[1]), '$v_2$')
    elm.Line().right().at((0, p[1])).length(0.4)
    elm.Resistor().right().label(r3, fontsize=LETRA_R)
    elm.Line().right().tox(p[0])
    nodo(p, '$p$', loc='right', ofst=(0.1, -0.3), fontsize=22)
    elm.Resistor().down().at(p).label(r4, loc='bot', fontsize=LETRA_R)
    elm.Ground()
    return salida


def problema_5_22(destinos: list[pathlib.Path]) -> None:
    """El inversor de ganancia −15 diseñado en el problema 5.22: R1 = 10 kΩ y Rf = 150 kΩ."""
    with dibujo() as d:
        op, salida = _sumador([('$v_s$', '$R_1$ = 10 kΩ')], '$R_f$ = 150 kΩ')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        secundario(op.center[0], -3.4, 'ganancia $-R_f/R_1 = -15$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-22')


def problema_5_35(destinos: list[pathlib.Path]) -> None:
    """El no inversor de ganancia 10 diseñado en el problema 5.35: R1 = 10 kΩ a tierra y Rf = 90 kΩ."""
    with dibujo() as d:
        salida, in2 = _no_inversor('$R_1$ = 10 kΩ', '$R_f$ = 90 kΩ', None)
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        elm.Line().left().at(in2).length(0.4)
        elm.Line().down().length(1.2)
        elm.Line().left().length(1.6)
        _entrada((in2[0] - 2.0, in2[1] - 1.2), '$v_i$')
        secundario(salida[0] - 2.2, -3.6, 'ganancia $1 + R_f/R_1 = 10$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-35')


def problema_5_41(destinos: list[pathlib.Path]) -> None:
    """El promediador de cuatro entradas del problema 5.41: entradas de 40 kΩ y Rf = 10 kΩ."""
    with dibujo() as d:
        entradas = [(f'$v_{k}$', '40 kΩ') for k in range(1, 5)]
        _, salida = _sumador(entradas, '$R_f$ = 10 kΩ')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
    guardar(d, destinos, 'esquema-problema-5-41')


def problema_5_42(destinos: list[pathlib.Path]) -> None:
    """El sumador de tres entradas de 30 kΩ del problema 5.42, con la realimentación Rf que se busca."""
    with dibujo() as d:
        entradas = [(f'$v_{k}$', f'$R_{k}$ = 30 kΩ') for k in range(1, 4)]
        _, salida = _sumador(entradas, '$R_f$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
    guardar(d, destinos, 'esquema-problema-5-42')


def problema_5_43(destinos: list[pathlib.Path]) -> None:
    """El sumador de cuatro entradas de 12 kΩ del problema 5.43, con la realimentación Rf que se busca."""
    with dibujo() as d:
        entradas = [(f'$v_{k}$', f'$R_{k}$ = 12 kΩ') for k in range(1, 5)]
        _, salida = _sumador(entradas, '$R_f$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
    guardar(d, destinos, 'esquema-problema-5-43')


def problema_5_45(destinos: list[pathlib.Path]) -> None:
    """El circuito de vo = 3v1 − 2v2 del problema 5.45: v1 a la no inversora, v2 por 10 kΩ y Rf = 20 kΩ."""
    with dibujo() as d:
        salida, in2 = _no_inversor('10 kΩ', '20 kΩ', '$v_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        elm.Line().left().at(in2).length(0.4)
        elm.Line().down().length(1.2)
        elm.Line().left().tox(0)
        _entrada((0, in2[1] - 1.2), '$v_1$')
        secundario(salida[0] - 2.6, -3.6, '$v_o = 3v_1 - 2v_2$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-45')


def problema_5_46(destinos: list[pathlib.Path]) -> None:
    """Los dos amplificadores del problema 5.46: inversor de v2 (va = −v2) y sumador inversor de v1, va y v3."""
    with dibujo() as d:
        # Etapa 2 arriba a la derecha; su segunda entrada es va, la salida de la etapa 1.
        x2 = 12.6
        entradas = [('$v_1$', '30 kΩ'), (None, '30 kΩ'), ('$v_3$', '20 kΩ')]
        op2, salida = _sumador(entradas, '10 kΩ', x0=x2, n='$n_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        # Etapa 1 a la izquierda: inversor de ganancia −1; su salida baja hasta la entrada va de la etapa 2.
        y1 = -SEPARACION
        op1, salida1 = _sumador([('$v_2$', '10 kΩ')], '10 kΩ', y0=0.6, n='$n_1$', borne=False)
        nodo(salida1, '$v_a$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((salida1[0] + 1, salida1[1])).tox(salida1[0] + 1.4)
        elm.Line().down().toy(y1)
        elm.Line().right().tox(x2)
        secundario(op1.center[0], -2.6, 'etapa 1: $v_a = -v_2$', fontsize=NOTA_PT)
        secundario(op2.center[0], -2.8, 'etapa 2', fontsize=NOTA_PT)
        secundario(x2 + 2.4, -4.8, '$v_o = -(v_1/3 + v_a/3 + v_3/2)$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-46')


def problema_5_49(destinos: list[pathlib.Path]) -> None:
    """El amplificador de diferencia del problema 5.49: ganancia 2 y 10 kΩ por entrada en modo común."""
    with dibujo() as d:
        salida = _diferencia('$R_1$ = 10/3 kΩ', '$R_2$ = 20/3 kΩ', '$R_3$ = 10/3 kΩ', '$R_4$ = 20/3 kΩ')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        secundario(salida[0] - 0.6, -5.4, '$v_o = 2(v_2 - v_1)$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-49')


def problema_5_50(destinos: list[pathlib.Path]) -> None:
    """Los dos diseños del problema 5.50: a) un amplificador de diferencia; b) un inversor y un sumador inversor."""
    with dibujo() as d:
        salida = _diferencia('10 kΩ', '20 kΩ', '10 kΩ', '20 kΩ')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        secundario(salida[0] - 0.6, -5.4, 'a) $v_o = 2(v_2 - v_1)$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-50a')
    with dibujo() as d:
        x2 = 12.6
        op2, salida = _sumador([('$v_1$', '10 kΩ'), (None, '10 kΩ')], '20 kΩ', x0=x2, n='$n_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        y1 = -SEPARACION
        op1, salida1 = _sumador([('$v_2$', '10 kΩ')], '10 kΩ', y0=0.6, n='$n_1$', borne=False)
        nodo(salida1, '$v_a$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((salida1[0] + 1, salida1[1])).tox(salida1[0] + 1.4)
        elm.Line().down().toy(y1)
        elm.Line().right().tox(x2)
        secundario(op1.center[0], -2.6, 'etapa 1: $v_a = -v_2$', fontsize=NOTA_PT)
        secundario(op2.center[0], -2.8, 'etapa 2', fontsize=NOTA_PT)
        secundario(x2 + 2.4, -3.4, 'b) $v_o = -2(v_1 + v_a) = 2(v_2 - v_1)$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-50b')


def problema_5_51(destinos: list[pathlib.Path]) -> None:
    """El restador de dos amplificadores del problema 5.51: inversor de v1 (va = −v1) y sumador inversor de va y v2."""
    with dibujo() as d:
        x2 = 12.6
        op2, salida = _sumador([('$v_2$', '10 kΩ'), (None, '10 kΩ')], '10 kΩ', x0=x2, n='$n_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        y1 = -SEPARACION
        op1, salida1 = _sumador([('$v_1$', '10 kΩ')], '10 kΩ', y0=0.6, n='$n_1$', borne=False)
        nodo(salida1, '$v_a$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((salida1[0] + 1, salida1[1])).tox(salida1[0] + 1.4)
        elm.Line().down().toy(y1)
        elm.Line().right().tox(x2)
        secundario(op1.center[0], -2.6, 'etapa 1: $v_a = -v_1$', fontsize=NOTA_PT)
        secundario(op2.center[0], -2.8, 'etapa 2', fontsize=NOTA_PT)
        secundario(x2 + 2.4, -3.4, '$v_o = -(v_2 + v_a) = v_1 - v_2$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-51')


def problema_5_52(destinos: list[pathlib.Path]) -> None:
    """El circuito de vo = 2v1 + 4v2 − 5v3 − v4 del problema 5.52: dos sumadores inversores (de 10 a 50 Ω)."""
    with dibujo() as d:
        x2 = 12.6
        entradas = [('$v_3$', '10 Ω'), (None, '50 Ω'), ('$v_4$', '50 Ω')]
        op2, salida = _sumador(entradas, '50 Ω', x0=x2, n='$n_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        y1 = -SEPARACION
        op1, salida1 = _sumador([('$v_1$', '20 Ω'), ('$v_2$', '10 Ω')], '40 Ω', y0=1.4, n='$n_1$', borne=False)
        nodo(salida1, '$v_a$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((salida1[0] + 1, salida1[1])).tox(salida1[0] + 1.4)
        elm.Line().down().toy(y1)
        elm.Line().right().tox(x2)
        secundario(op1.center[0], -2.6, 'etapa 1: $v_a = -(2v_1 + 4v_2)$', fontsize=NOTA_PT)
        secundario(op2.center[0], -2.8, 'etapa 2', fontsize=NOTA_PT)
        secundario(x2 + 2.4, -4.8, '$v_o = -(v_a + 5v_3 + v_4)$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-52')


def problema_5_83(destinos: list[pathlib.Path]) -> None:
    """El convertidor digital-analógico de seis bits del problema 5.83: sumador inversor de pesos binarios."""
    with dibujo() as d:
        valores = ('10', '20', '40', '80', '160', '320')
        entradas = [(f'$V_{k}$', f'{r} kΩ') for k, r in enumerate(valores, start=1)]
        op, salida = _sumador(entradas, '$R_f$ = 10 kΩ')
        nodo(salida, '$V_o$', loc='bot', ofst=None, fontsize=22)
        secundario(op.center[0] + 0.4, -4.6, 'bits de 0 o 1 V', fontsize=NOTA_PT)
        secundario(op.center[0] + 0.4, -5.8, '$-V_o = V_1 + V_2/2 + \\cdots + V_6/32$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-83')


def problema_5_89(destinos: list[pathlib.Path]) -> None:
    """El circuito de vo = 12vs − 10 del problema 5.89: inversor de vs y sumador inversor con una batería de 6 V."""
    with dibujo() as d:
        x2 = 12.6
        op2, salida = _sumador([(None, '10 kΩ'), (None, '6 kΩ')], '10 kΩ', x0=x2, n='$n_2$')
        nodo(salida, '$v_o$', loc='bot', ofst=None, fontsize=22)
        # La batería alimenta la segunda entrada del sumador, con el + hacia el resistor de 6 kΩ.
        y1 = -SEPARACION
        elm.Line().left().at((x2, y1)).length(0.6)
        elm.Battery().down().label('6 V', loc='bot').label(('+', '', '−'), loc='top')
        elm.Ground()
        # Etapa 1 a la izquierda, a una altura que deja su salida va en la fila de la primera entrada.
        op1, salida1 = _sumador([('$v_s$', '10 kΩ')], '120 kΩ', y0=0.625, n='$n_1$', borne=False)
        nodo(salida1, '$v_a$', loc='bot', ofst=None, fontsize=22)
        elm.Line().right().at((salida1[0] + 1, salida1[1])).tox(x2)
        secundario(op1.center[0], -2.9, 'etapa 1: $v_a = -12v_s$', fontsize=NOTA_PT)
        secundario(op2.center[0], -2.8, 'etapa 2', fontsize=NOTA_PT)
        secundario(x2 + 5.6, -4.6, '$v_o = -(v_a + 10\\cdot 6/6) = 12v_s - 10$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-5-89')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_5_22(destinos)
    problema_5_35(destinos)
    problema_5_41(destinos)
    problema_5_42(destinos)
    problema_5_43(destinos)
    problema_5_45(destinos)
    problema_5_46(destinos)
    problema_5_49(destinos)
    problema_5_50(destinos)
    problema_5_51(destinos)
    problema_5_52(destinos)
    problema_5_83(destinos)
    problema_5_89(destinos)


if __name__ == '__main__':
    main()
