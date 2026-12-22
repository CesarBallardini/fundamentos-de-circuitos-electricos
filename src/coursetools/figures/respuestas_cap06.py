"""Esquemas propios de las respuestas del capítulo 6: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap06 docs/respuestas/img/cap06
"""

import pathlib
import sys
from typing import TYPE_CHECKING

from coursetools.figures.esquemas import AZUL, corriente, dibujo, elm, guardar, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Sequence

ALTO = 4.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes
LETRA = 18  # los rótulos de los elementos de los circuitos con amplificadores operacionales
SEPARACION = 1.8  # distancia vertical entre las entradas de un sumador


def _entrada(punto: tuple[float, float], nombre: str) -> None:
    """Un borne de entrada abierto en punto, con su nombre a la izquierda."""
    nodo(punto, nombre, loc='left', ofst=(-0.1, 0), fontsize=22, abierto=True)


def _etapa(
    entradas: Sequence[tuple[str, type[elm.Element], str]],
    retro: type[elm.Element],
    rotulo_retro: str,
    salida: str,
    x0: float = 0.0,
    y0: float = 0.0,
    n: str = '$n$',
) -> elm.Element:
    """Una etapa inversora: cada entrada (nombre, elemento, rótulo) llega por su elemento a la entrada inversora.

    Las entradas van de arriba hacia abajo desde (x0, y0); la primera queda a la altura de la entrada inversora.
    retro es el elemento de realimentación (un capacitor en un integrador, un resistor en un diferenciador o un
    inversor); la entrada no inversora va a tierra y la salida termina en un borne con su nombre.
    Devuelve el amplificador.
    """
    barra_x = x0 + 4.4
    for k, (nombre, elemento, rotulo) in enumerate(entradas):
        y = y0 - k * SEPARACION
        _entrada((x0, y), nombre)
        elm.Line().right().at((x0, y)).length(0.4)
        elemento().right().label(rotulo, fontsize=LETRA)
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
    retro().right().tox(salida_x).label(rotulo_retro, fontsize=LETRA)
    elm.Line().down().toy(op.out[1])
    elm.Line().right().at(op.out).tox(salida_x + 1)
    elm.Dot(open=True)
    nodo((salida_x, float(op.out[1])), salida, loc='bot', ofst=None, fontsize=22)
    return op


def _formula(x: float, y: float, texto: str) -> None:
    """Una nota gris con una integral, centrada en (x, y), y un hueco invisible que deja lugar a sus límites."""
    secundario(x, y, texto, fontsize=NOTA_PT)
    elm.Gap().down().at((x, y + 0.6)).length(1.2)


def _integrador(r: str, c: str, entrada: str = '$v_i$', salida: str = '$v_o$') -> elm.Element:
    """Un integrador inversor: r de la entrada a la entrada inversora y c de la salida a esa entrada."""
    return _etapa([(entrada, elm.Resistor, r)], elm.Capacitor, c, salida)


def _diferenciador(c: str, r: str) -> elm.Element:
    """Un diferenciador inversor: c de la entrada a la entrada inversora y r de la salida a esa entrada."""
    return _etapa([('$v_i$', elm.Capacitor, c)], elm.Resistor, r, '$v_o$')


def _fuente(x: float, rotulo: str, valor: str = '') -> None:
    """Fuente de tensión (+ arriba) de (x, 0) a (x, ALTO), con su rótulo a la izquierda y su valor a la derecha."""
    elm.Line().up().at((x, 0)).length(0.5)
    elm.SourceV().up().label(rotulo, loc='top').label(valor, loc='bot')
    elm.Line().up().toy(ALTO)


def _rama(x: float, elemento: type[elm.Element], rotulo: str) -> None:
    """Un elemento vertical de (x, ALTO) a (x, 0), con su rótulo a la derecha y tramos de conductor."""
    elm.Line().down().at((x, ALTO)).length(0.5)
    elemento().down().label(rotulo, loc='bot')
    elm.Line().down().toy(0)


def problema_6_12(destinos: list[pathlib.Path]) -> None:
    """La tensión 6e^(−2000t) V sobre el capacitor de 100 mF en paralelo con el resistor de 12 Ω."""
    with dibujo() as d:
        _fuente(0, '$v$')
        elm.Line().right().at((0, ALTO)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        _rama(4, elm.Capacitor, '100 mF')
        _rama(8, elm.Resistor, '12 Ω')
        corriente(d, (1.2, ALTO), 'right', '$i$')
        secundario(4.0, -1.0, '$v = 6e^{-2000t}$ V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-12')


def problema_6_14(destinos: list[pathlib.Path]) -> None:
    """Las ramas 20 pF–60 pF y 30 pF–70 pF, cada una en serie, en paralelo entre los terminales a y b."""
    alto = 2 * ALTO
    with dibujo() as d:
        elm.Line().right().at((0, alto)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        for x, arriba, abajo in ((4, '20 pF', '60 pF'), (8, '30 pF', '70 pF')):
            elm.Line().down().at((x, alto)).length(0.5)
            elm.Capacitor().down().label(arriba, loc='bot')
            elm.Line().down().toy(ALTO)
            elm.Capacitor().down().label(abajo, loc='bot')
            elm.Line().down().toy(0)
        nodo((0, alto), 'a', loc='left', ofst=(-0.1, 0), abierto=True)
        nodo((0, 0), 'b', loc='left', ofst=(-0.1, 0), abierto=True)
        secundario(0.2, ALTO, '$C_{eq}$', fontsize=22)
    guardar(d, destinos, 'esquema-problema-6-14')


def problema_6_15(destinos: list[pathlib.Path]) -> None:
    """La fuente de 100 V con los capacitores de 20 µF y 30 µF: a) en paralelo, b) en serie."""
    with dibujo() as d:
        _fuente(0, '100 V')
        elm.Line().right().at((0, ALTO)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        _rama(4, elm.Capacitor, '20 µF')
        _rama(8, elm.Capacitor, '30 µF')
        secundario(4.0, -1.0, 'a) en paralelo', fontsize=NOTA_PT)

        _fuente(13, '100 V')
        elm.Line().right().at((13, ALTO)).length(0.5)
        elm.Capacitor().right().label('20 µF', loc='top')
        elm.Line().right().tox(19)
        elm.Line().right().at((13, 0)).tox(19)
        _rama(19, elm.Capacitor, '30 µF')
        secundario(16.5, -1.0, 'b) en serie', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-15')


def problema_6_26(destinos: list[pathlib.Path]) -> None:
    """La fuente de 150 V con C1 = 5 µF, C2 = 10 µF y C3 = 20 µF en paralelo."""
    with dibujo() as d:
        _fuente(0, '150 V')
        elm.Line().right().at((0, ALTO)).tox(15)
        elm.Line().right().at((0, 0)).tox(15)
        _rama(4, elm.Capacitor, '$C_1$ = 5 µF')
        _rama(9.5, elm.Capacitor, '$C_2$ = 10 µF')
        _rama(15, elm.Capacitor, '$C_3$ = 20 µF')
    guardar(d, destinos, 'esquema-problema-6-26')


def problema_6_44(destinos: list[pathlib.Path]) -> None:
    """El reactor de 100 mH en paralelo con el resistor de 2 kΩ, con la corriente iL del reactor."""
    with dibujo() as d:
        elm.Line().right().at((0, ALTO)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        nodo((0, ALTO), 'a', loc='left', ofst=(-0.1, 0), abierto=True)
        nodo((0, 0), 'b', loc='left', ofst=(-0.1, 0), abierto=True)
        for x, elemento, valor, tension in ((4, elm.Inductor, '100 mH', '$v_L$'), (8, elm.Resistor, '2 kΩ', '$v_R$')):
            elm.Line().down().at((x, ALTO)).length(0.5)
            elemento().down().label(valor, loc='bot').label(('+', tension, '−'), loc='top')
            elm.Line().down().toy(0)
        corriente(d, (4, ALTO - 0.1), 'down', '$i_L$', loc='bot', largo=0.5)
        secundario(6.0, -1.0, '$i_L = 50e^{-400t}$ mA', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-44')


def problema_6_50(destinos: list[pathlib.Path]) -> None:
    """Las ramas 16 mH–14 mH y 24 mH–36 mH, cada una en serie, en paralelo entre los terminales a y b."""
    alto = 2 * ALTO
    with dibujo() as d:
        elm.Line().right().at((0, alto)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        for x, arriba, abajo in ((4, '16 mH', '14 mH'), (8, '24 mH', '36 mH')):
            elm.Line().down().at((x, alto)).length(0.5)
            elm.Inductor().down().label(arriba, loc='bot')
            elm.Line().down().toy(ALTO)
            elm.Inductor().down().label(abajo, loc='bot')
            elm.Line().down().toy(0)
        nodo((0, alto), 'a', loc='left', ofst=(-0.1, 0), abierto=True)
        nodo((0, 0), 'b', loc='left', ofst=(-0.1, 0), abierto=True)
        secundario(0.2, ALTO, '$L_{eq}$', fontsize=22)
    guardar(d, destinos, 'esquema-problema-6-50')


def problema_6_67(destinos: list[pathlib.Path]) -> None:
    """El integrador inversor de R = 50 kΩ y C = 0.04 µF con la entrada 10 sen 50t mV."""
    with dibujo() as d:
        op = _integrador('$R$ = 50 kΩ', '$C$ = 0.04 µF')
        secundario(op.center[0], -3.4, r'$v_i = 10\,\mathrm{sen}\,50t$ mV', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-67')


def problema_6_68(destinos: list[pathlib.Path]) -> None:
    """El integrador inversor de R = 50 kΩ y C = 100 µF con 10 V de cd desde t = 0 y saturación en ±12 V."""
    with dibujo() as d:
        op = _integrador('$R$ = 50 kΩ', '$C$ = 100 µF')
        secundario(op.center[0], -3.4, '$v_i = 10$ V desde $t = 0$; saturación en ±12 V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-68')


def problema_6_69(destinos: list[pathlib.Path]) -> None:
    """El integrador inversor de R = 4 MΩ y C = 1 µF; la entrada es la de la figura 6.88."""
    with dibujo() as d:
        op = _integrador('$R$ = 4 MΩ', '$C$ = 1 µF')
        secundario(op.center[0], -3.4, '$v_i$: la forma de onda de la figura 6.88', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-69')


def problema_6_70(destinos: list[pathlib.Path]) -> None:
    """El integrador diseñado en el problema 6.70: R = 100 kΩ y C = 0.2 µF dan vo = −50∫vi dt."""
    with dibujo() as d:
        op = _integrador('$R$ = 100 kΩ', '$C$ = 0.2 µF')
        _formula(op.center[0], -3.4, r'$v_o = -50\int_0^t v_i\,dt$')
    guardar(d, destinos, 'esquema-problema-6-70')


def problema_6_71(destinos: list[pathlib.Path]) -> None:
    """El integrador sumador del problema 6.71: entradas de 500, 125 y 50 kΩ y C = 2 µF."""
    with dibujo() as d:
        entradas = [
            ('$v_1$', elm.Resistor, '$R_1$ = 500 kΩ'),
            ('$v_2$', elm.Resistor, '$R_2$ = 125 kΩ'),
            ('$v_3$', elm.Resistor, '$R_3$ = 50 kΩ'),
        ]
        op = _etapa(entradas, elm.Capacitor, '$C$ = 2 µF', '$v_o$')
        _formula(op.center[0] - 1.0, -5.0, r'$v_o = -\int_0^t (v_1 + 4v_2 + 10v_3)\,dt$')
    guardar(d, destinos, 'esquema-problema-6-71')


def problema_6_75(destinos: list[pathlib.Path]) -> None:
    """El diferenciador de C = 10 µF y R = 250 kΩ con la entrada en rampa de 12 mV/s."""
    with dibujo() as d:
        op = _diferenciador('$C$ = 10 µF', '$R$ = 250 kΩ')
        secundario(op.center[0], -3.4, '$v_i = 12t$ mV', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-75')


def problema_6_76(destinos: list[pathlib.Path]) -> None:
    """El diferenciador de C = 10 µF y R = 50 kΩ con la entrada de pendientes +20 V/s y −10 V/s."""
    with dibujo() as d:
        op = _diferenciador('$C$ = 10 µF', '$R$ = 50 kΩ')
        secundario(op.center[0], -3.4, '$v_i$: +20 V/s durante 5 ms y −10 V/s durante 10 ms', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-76')


def problema_6_78(destinos: list[pathlib.Path]) -> None:
    """La computadora analógica del problema 6.78: integradores A y B y un inversor, unidos por los bornes."""
    with dibujo() as d:
        entradas_a = [
            (r'$10\,\mathrm{sen}\,2t$', elm.Resistor, '1 MΩ'),
            ('$x$', elm.Resistor, '500 kΩ'),
            ('$z$', elm.Resistor, '1 MΩ'),
        ]
        op_a = _etapa(entradas_a, elm.Capacitor, '1 µF', '$x$', n='$n_A$')
        secundario(op_a.center[0], -4.6, "A: $x = -v'$, $x(0) = 0$", fontsize=NOTA_PT)
        op_b = _etapa([('$x$', elm.Resistor, '1 MΩ')], elm.Capacitor, '1 µF', '$v$', x0=13.0, n='$n_B$')
        secundario(op_b.center[0], -3.0, 'B: $v(0) = 2$ V', fontsize=NOTA_PT)
        op_i = _etapa([('$v$', elm.Resistor, '1 MΩ')], elm.Resistor, '1 MΩ', '$z$', x0=13.0, y0=-6.6, n='$n_I$')
        secundario(op_i.center[0], -9.8, 'inversor: $z = -v$', fontsize=NOTA_PT)
        secundario(5.0, -5.8, 'los bornes del mismo nombre están unidos', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-78')


def problema_6_79(destinos: list[pathlib.Path]) -> None:
    """La computadora analógica del problema 6.79: un integrador (salida w = −y) y un inversor (salida y)."""
    with dibujo() as d:
        entradas = [('$f$', elm.Resistor, '1 MΩ'), ('$w$', elm.Resistor, '250 kΩ')]
        op = _etapa(entradas, elm.Capacitor, '1 µF', '$w$')
        secundario(op.center[0], -3.0, '$w = -y$, $w(0) = -1$ V', fontsize=NOTA_PT)
        op_i = _etapa([('$w$', elm.Resistor, '1 MΩ')], elm.Resistor, '1 MΩ', '$y$', x0=13.0, n='$n_I$')
        secundario(op_i.center[0], -3.0, 'inversor: $y = -w$', fontsize=NOTA_PT)
        secundario(10.0, -4.2, 'los bornes del mismo nombre están unidos', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-79')


def problema_6_81(destinos: list[pathlib.Path]) -> None:
    """La computadora analógica del problema 6.81: integradores A y B y un inversor, unidos por los bornes."""
    with dibujo() as d:
        entradas_a = [('$f$', elm.Resistor, '500 kΩ'), ('$v$', elm.Resistor, '200 kΩ')]
        op_a = _etapa(entradas_a, elm.Capacitor, '1 µF', '$x$', n='$n_A$')
        secundario(op_a.center[0], -3.0, "A: $x = v'$", fontsize=NOTA_PT)
        op_b = _etapa([('$x$', elm.Resistor, '1 MΩ')], elm.Capacitor, '1 µF', '$u$', x0=13.0, n='$n_B$')
        secundario(op_b.center[0], -3.0, 'B: $u = -v$', fontsize=NOTA_PT)
        op_i = _etapa([('$u$', elm.Resistor, '1 MΩ')], elm.Resistor, '1 MΩ', '$v$', x0=13.0, y0=-6.6, n='$n_I$')
        secundario(op_i.center[0], -9.8, 'inversor: $v = -u$', fontsize=NOTA_PT)
        secundario(5.0, -5.8, 'los bornes del mismo nombre están unidos', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-81')


def problema_6_82(destinos: list[pathlib.Path]) -> None:
    """El no inversor del problema 6.82: Ri = 100 kΩ a tierra y, de la salida a n, Rf = 900 kΩ en serie con 5 µF."""
    with dibujo() as d:
        # Amplificador dado vuelta: la entrada no inversora arriba, para que vs entre derecho.
        op = elm.Opamp(leads=True).flip().right().at((5.0, 0)).anchor('in2')
        _entrada((0, 0), '$v_s$')
        elm.Line().right().at((0, 0)).tox(op.in2[0])
        n = (float(op.in1[0]) - 0.8, float(op.in1[1]))
        nodo(n, '$n$', loc='top', ofst=(-0.3, 0.05), fontsize=22)
        elm.Line().right().at(n).tox(op.in1[0])
        elm.Line().left().at(n).length(1.4)
        elm.Resistor().down().label('$R_i$ = 100 kΩ', loc='top', fontsize=LETRA)
        elm.Ground()
        salida_x = n[0] + 7.6  # la realimentación pasa por debajo, con lugar para los dos rótulos
        elm.Line().down().at(n).length(1.8)
        elm.Resistor().right().length(4.0).label('$R_f$ = 900 kΩ', loc='bot', fontsize=LETRA)
        elm.Capacitor().right().tox(salida_x).label('$C$ = 5 µF', loc='bot', fontsize=LETRA)
        elm.Line().up().toy(op.out[1])
        elm.Line().right().at(op.out).tox(salida_x + 1)
        elm.Dot(open=True)
        nodo((salida_x, float(op.out[1])), '$v_o$', loc='top', ofst=None, fontsize=22)
        _formula(op.center[0], 2.0, r'$v_o = 10v_s + 2\int v_s\,dt$')
    guardar(d, destinos, 'esquema-problema-6-82')


def problema_6_86(destinos: list[pathlib.Path]) -> None:
    """El modelo del motor: 12 Ω en serie con 200 mH entre los terminales a y b, recorrido por i."""
    with dibujo() as d:
        elm.Line().right().at((0, ALTO)).tox(4)
        elm.Resistor().down().label('12 Ω', loc='bot').toy(ALTO / 2)
        elm.Inductor().down().label('200 mH', loc='bot').toy(-ALTO / 2)
        elm.Line().left().tox(0)
        nodo((0, ALTO), 'a', loc='left', ofst=(-0.1, 0), abierto=True)
        nodo((0, -ALTO / 2), 'b', loc='left', ofst=(-0.1, 0), abierto=True)
        corriente(d, (0.6, ALTO), 'right', '$i$')
        elm.Gap().down().at((0, ALTO)).toy(-ALTO / 2).label(('+', '$v$', '−'), loc='bot', color=AZUL)
        secundario(2.0, -3.4, '$i = 2te^{-10t}$ A', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-6-86')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_6_12(destinos)
    problema_6_14(destinos)
    problema_6_15(destinos)
    problema_6_26(destinos)
    problema_6_44(destinos)
    problema_6_50(destinos)
    problema_6_67(destinos)
    problema_6_68(destinos)
    problema_6_69(destinos)
    problema_6_70(destinos)
    problema_6_71(destinos)
    problema_6_75(destinos)
    problema_6_76(destinos)
    problema_6_78(destinos)
    problema_6_79(destinos)
    problema_6_81(destinos)
    problema_6_82(destinos)
    problema_6_86(destinos)


if __name__ == '__main__':
    main()
