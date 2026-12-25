"""Esquemas propios de las respuestas del capítulo 14: los problemas que dan su circuito sin figura.

Un RLC en serie se dibuja como un lazo con la fuente de tensión a la izquierda; uno en paralelo, con la fuente de
corriente a la izquierda y una rama por elemento; una red sin fuente, entre dos bornes abiertos con la flecha de su
impedancia. Los datos de un diseño (ω0, Q, B, fc) van como notas grises.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap14 docs/respuestas/img/cap14
"""

import pathlib
import sys
from typing import TYPE_CHECKING

from coursetools.figures.esquemas import AZUL, NOTA, corriente, dibujo, elm, guardar, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Sequence

ALTO = 6.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes

# Un elemento del dibujo: su clase de schemdraw y su rótulo.
type Elemento = tuple[type[elm.Element], str]


def _fuente_tension(rotulo: str) -> None:
    """Fuente de tensión (+ arriba) en x = 0, de 0 a ALTO, con su rótulo a la izquierda."""
    elm.Line().up().at((0, 0)).length((ALTO - 3) / 2)
    elm.SourceV().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(ALTO)


def _fuente_corriente(rotulo: str) -> None:
    """Fuente de corriente en x = 0, de 0 a ALTO, con la flecha hacia arriba y su rótulo a la izquierda."""
    elm.Line().up().at((0, 0)).length((ALTO - 3) / 2)
    elm.SourceI().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(ALTO)


def _bornes(rotulo: str) -> None:
    """Dos bornes abiertos en x = 0 (arriba y abajo) y la flecha de la impedancia vista desde ellos."""
    elm.Dot(open=True).at((0, ALTO))
    elm.Dot(open=True).at((0, 0))
    elm.Arrow(headwidth=0.4, headlength=0.45, lw=2.2).at((-0.4, ALTO / 2)).right().length(1.4).label(rotulo, loc='top')


def _arriba(elementos: Sequence[Elemento]) -> float:
    """Los elementos en serie sobre el conductor de arriba, desde (0, ALTO) hacia la derecha; da la x final."""
    elm.Line().right().at((0, ALTO)).length(0.5)
    x = 0.5
    for clase, rotulo in elementos:
        x = clase().right().label(rotulo, loc='top').end[0]
        x = elm.Line().right().length(0.5).end[0]
    return x


def _rama(x: float, elementos: Sequence[Elemento]) -> None:
    """Una rama vertical de (x, ALTO) a (x, 0), con sus elementos en serie y los rótulos a la derecha."""
    previo = (ALTO - 3 * len(elementos)) / 2
    y = ALTO - previo
    elm.Line().down().at((x, ALTO)).toy(y)
    for clase, rotulo in elementos:
        y = clase().down().at((x, y)).label(rotulo, loc='bot').end[1]
    elm.Line().down().at((x, y)).toy(0)


def _caja(x0: float, y0: float, x1: float, y1: float, rotulo: str, y_rotulo: float) -> None:
    """Rectángulo de trazos de (x0, y0) a (x1, y1) que agrupa los elementos de un dispositivo, con su nombre."""
    esquinas = ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
    for desde, hasta in zip(esquinas, esquinas[1:], strict=False):
        elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)
    secundario((x0 + x1) / 2, y_rotulo, rotulo, fontsize=NOTA_PT)


def _notas(x: float, lineas: Sequence[str], y: float = -1.0) -> None:
    """Notas grises centradas en x, una por renglón, desde y hacia abajo."""
    for k, texto in enumerate(lineas):
        secundario(x, y - k, texto, fontsize=NOTA_PT)


def _serie(fuente: str | None, arriba: Sequence[Elemento], derecha: Sequence[Elemento]) -> float:
    """Lazo en serie: la fuente (o los bornes, si fuente es None), los elementos de arriba y los de la derecha.

    Da la abscisa de la rama de la derecha.
    """
    if fuente is None:
        _bornes('$\\mathbf{Z}$')
    else:
        _fuente_tension(fuente)
    x = _arriba(arriba)
    _rama(x, derecha)
    elm.Line().left().at((x, 0)).tox(0)
    return x


def _paralelo(fuente: str | None, ramas: Sequence[Elemento], paso: float = 4.0) -> float:
    """Fuente de corriente (o bornes, si fuente es None) y una rama por elemento, en paralelo; da la x final."""
    if fuente is None:
        _bornes('$\\mathbf{Z}$')
    else:
        _fuente_corriente(fuente)
    x_fin = paso * len(ramas)
    elm.Line().right().at((0, ALTO)).tox(x_fin)
    elm.Line().right().at((0, 0)).tox(x_fin)
    for k, rama in enumerate(ramas, start=1):
        _rama(paso * k, [rama])
        if k < len(ramas):
            elm.Dot().at((paso * k, ALTO))
            elm.Dot().at((paso * k, 0))
    return x_fin


def _filtro(serie: Elemento, derivacion: Elemento) -> float:
    """Fuente vi, un elemento en serie arriba y otro en derivación, con los bornes de salida vo; da la x de vo."""
    _fuente_tension('$v_i$')
    x_rama = _arriba([serie]) + 0.5
    elm.Line().right().at((x_rama - 0.5, ALTO)).tox(x_rama + 3.5)
    _rama(x_rama, [derivacion])
    x_salida = x_rama + 3.5
    elm.Line().left().at((x_salida, 0)).tox(0)
    elm.Dot().at((x_rama, ALTO))
    elm.Dot().at((x_rama, 0))
    elm.Dot(open=True).at((x_salida, ALTO))
    elm.Dot(open=True).at((x_salida, 0))
    elm.Gap().down().at((x_salida, ALTO)).toy(0).label(('+', '$v_o$', '−'), loc='bot', color=AZUL)
    return x_salida


def problema_14_25(destinos: list[pathlib.Path]) -> None:
    """Red RLC en serie de 2 kΩ, 40 mH y 1 µF, vista desde sus bornes."""
    with dibujo() as d:
        x = _serie(None, [(elm.Resistor, '2 kΩ'), (elm.Inductor, '40 mH')], [(elm.Capacitor, '1 µF')])
        _notas(x / 2, ['en $\\omega_0/4$, $\\omega_0/2$, $\\omega_0$, $2\\omega_0$ y $4\\omega_0$'])
    guardar(d, destinos, 'esquema-problema-14-25')


def problema_14_26(destinos: list[pathlib.Path]) -> None:
    """Bobina de 3 Ω y 100 mH en serie con 50 pF, 6 Ω y un generador de 110 V rms."""
    with dibujo() as d:
        x = _serie(
            '110 V rms',
            [(elm.Resistor, '3 Ω'), (elm.Inductor, '100 mH'), (elm.Capacitor, '50 pF')],
            [(elm.Resistor, '6 Ω')],
        )
        _caja(0.3, ALTO - 1.0, 6.7, ALTO + 1.6, 'bobina', ALTO + 2.2)
        _notas(x / 2, ['frecuencia variable'])
    guardar(d, destinos, 'esquema-problema-14-26')


def problema_14_27(destinos: list[pathlib.Path]) -> None:
    """RLC en serie a diseñar con ω0 = 40 rad/s y B = 10 rad/s."""
    with dibujo() as d:
        x = _serie('$v_s$', [(elm.Resistor, '$R$'), (elm.Inductor, '$L$')], [(elm.Capacitor, '$C$')])
        _notas(x / 2, ['diseño: $\\omega_0$ = 40 rad/s, $B$ = 10 rad/s'])
    guardar(d, destinos, 'esquema-problema-14-27')


def problema_14_28(destinos: list[pathlib.Path]) -> None:
    """RLC en serie con R = 10 Ω, a diseñar con B = 20 rad/s y ω0 = 1000 rad/s."""
    with dibujo() as d:
        x = _serie('$v_s$', [(elm.Resistor, '10 Ω'), (elm.Inductor, '$L$')], [(elm.Capacitor, '$C$')])
        _notas(x / 2, ['diseño: $B$ = 20 rad/s, $\\omega_0$ = 1000 rad/s'])
    guardar(d, destinos, 'esquema-problema-14-28')


def problema_14_30(destinos: list[pathlib.Path]) -> None:
    """Bobina de 10 mH y 20 Ω en serie con el capacitor C y un generador de 120 V rms."""
    with dibujo() as d:
        x = _serie('120 V rms', [(elm.Resistor, '20 Ω'), (elm.Inductor, '10 mH')], [(elm.Capacitor, '$C$')])
        _caja(0.3, ALTO - 1.0, 6.7, ALTO + 1.6, 'bobina', ALTO + 2.2)
        corriente(d, (x / 2 + 0.4, 0), 'left', '$i$', loc='bot')
        _notas(x / 2, ['resonancia en 15 kHz'], y=-1.8)
    guardar(d, destinos, 'esquema-problema-14-30')


def _paralelo_rlc(destinos: list[pathlib.Path], nombre: str, r: str, ind: str, c: str, notas: Sequence[str]) -> None:
    """RLC en paralelo alimentado por la fuente de corriente is, con sus datos como notas."""
    with dibujo() as d:
        x = _paralelo('$i_s$', [(elm.Resistor, r), (elm.Inductor, ind), (elm.Capacitor, c)])
        _notas(x / 2, notas)
    guardar(d, destinos, nombre)


def problema_14_31(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con R = 10 Ω, a diseñar con ω0 = 10 rad/s y Q = 20."""
    _paralelo_rlc(
        destinos, 'esquema-problema-14-31', '10 Ω', '$L$', '$C$', ['diseño: $\\omega_0$ = 10 rad/s, $Q$ = 20']
    )


def problema_14_32(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con R = 60 Ω, L = 1 mH y C = 50 µF."""
    _paralelo_rlc(destinos, 'esquema-problema-14-32', '60 Ω', '1 mH', '50 µF', [])


def problema_14_34(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con una rama de 40 kΩ que resuena en 5.6 MHz con Q = 80."""
    _paralelo_rlc(destinos, 'esquema-problema-14-34', '40 kΩ', '$L$', '$C$', ['$f_0$ = 5.6 MHz, $Q$ = 80'])


def problema_14_35(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con R = 5 kΩ, L = 8 mH y C = 60 µF."""
    _paralelo_rlc(destinos, 'esquema-problema-14-35', '5 kΩ', '8 mH', '60 µF', [])


def problema_14_36(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo a diseñar con Y(ω0) = 25 mS, Q = 80 y ω0 = 200 krad/s."""
    _paralelo_rlc(
        destinos,
        'esquema-problema-14-36',
        '$R$',
        '$L$',
        '$C$',
        ['diseño: $Y(\\omega_0)$ = 25 mS, $Q$ = 80,', '$\\omega_0$ = 200 krad/s'],
    )


def problema_14_37(destinos: list[pathlib.Path]) -> None:
    """Los elementos del 14.25 (2 kΩ, 40 mH, 1 µF) en paralelo, vistos desde sus bornes."""
    with dibujo() as d:
        x = _paralelo(None, [(elm.Resistor, '2 kΩ'), (elm.Inductor, '40 mH'), (elm.Capacitor, '1 µF')])
        _notas(x / 2, ['en $\\omega_0/4$, $\\omega_0/2$, $\\omega_0$, $2\\omega_0$ y $4\\omega_0$'])
    guardar(d, destinos, 'esquema-problema-14-37')


def problema_14_40(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con R = 2 kΩ y frecuencias de media potencia de 86 y 90 kHz."""
    _paralelo_rlc(destinos, 'esquema-problema-14-40', '2 kΩ', '$L$', '$C$', ['$f_1$ = 86 kHz, $f_2$ = 90 kHz'])


def problema_14_47(destinos: list[pathlib.Path]) -> None:
    """Circuito LR en serie: 2 mH en serie y la salida en 10 kΩ."""
    with dibujo() as d:
        x = _filtro((elm.Inductor, '2 mH'), (elm.Resistor, '10 kΩ'))
        _notas(x / 2, [])
    guardar(d, destinos, 'esquema-problema-14-47')


def problema_14_51(destinos: list[pathlib.Path]) -> None:
    """Pasabajas RL a diseñar: 40 mH en serie, la salida en R, fc = 5 kHz."""
    with dibujo() as d:
        x = _filtro((elm.Inductor, '40 mH'), (elm.Resistor, '$R$'))
        _notas(x / 2, ['pasabajas, $f_c$ = 5 kHz'])
    guardar(d, destinos, 'esquema-problema-14-51')


def problema_14_52(destinos: list[pathlib.Path]) -> None:
    """Pasaaltas RL: R en serie y la salida en 40 mH, fc = 100 kHz."""
    with dibujo() as d:
        x = _filtro((elm.Resistor, '$R$'), (elm.Inductor, '40 mH'))
        _notas(x / 2, ['pasaaltas, $f_c$ = 100 kHz'])
    guardar(d, destinos, 'esquema-problema-14-52')


def _filtro_ramas(serie: Sequence[Elemento], ramas: Sequence[Sequence[Elemento]], paso: float = 3.5) -> float:
    """Fuente vi, elementos en serie arriba y una o más ramas en derivación, con la salida vo; da la x de vo.

    Cada rama es una lista de elementos en serie; con varias ramas, quedan en paralelo y vo es su tensión común.
    """
    _fuente_tension('$v_i$')
    x_rama = _arriba(serie) + 0.5
    x_salida = x_rama + paso * (len(ramas) - 1) + 3.5
    elm.Line().right().at((x_rama - 0.5, ALTO)).tox(x_salida)
    for k, rama in enumerate(ramas):
        x = x_rama + paso * k
        _rama(x, rama)
        elm.Dot().at((x, ALTO))
        elm.Dot().at((x, 0))
    elm.Line().left().at((x_salida, 0)).tox(0)
    elm.Dot(open=True).at((x_salida, ALTO))
    elm.Dot(open=True).at((x_salida, 0))
    elm.Gap().down().at((x_salida, ALTO)).toy(0).label(('+', '$v_o$', '−'), loc='bot', color=AZUL)
    return x_salida


def _inversor(entrada: Sequence[Elemento], realimentacion: Sequence[Elemento], nota: str) -> None:
    """Amplificador inversor: vi, los elementos de entrada en serie hasta la entrada inversora y la realimentación.

    Cada elemento de realimentación es una rama propia entre la entrada inversora y la salida, una sobre otra (en
    paralelo); la entrada no inversora va a tierra. La nota gris va debajo.
    """
    op = elm.Opamp(leads=True).right().at((7, 0)).anchor('in1')
    nodo_menos = (op.in1[0] - 0.6, op.in1[1])
    elm.Line().left().at(op.in1).tox(nodo_menos[0])
    for clase, rotulo in entrada:
        clase().left().label(rotulo, loc='top')
    elm.Line().left().length(0.5)
    elm.Dot(open=True).label('$v_i$', loc='left', color=AZUL)
    elm.Line().left().at(op.in2).length(0.5)
    elm.Line().down().length(0.8)
    elm.Ground()
    sale = (op.out[0] + 0.6, op.out[1])
    y = nodo_menos[1]
    for k, (clase, rotulo) in enumerate(realimentacion):
        alto = 2.0 if k == 0 else 2.2
        elm.Line().up().at((nodo_menos[0], y)).length(alto)
        y += alto
        clase().right().tox(sale[0]).label(rotulo, loc='top')
        elm.Line().down().toy(sale[1] if k == 0 else y - alto)
        if k > 0:
            elm.Dot().at((nodo_menos[0], y - alto))
            elm.Dot().at((sale[0], y - alto))
    elm.Dot().at(nodo_menos)
    elm.Line().right().at(op.out).tox(sale[0] + 1.2)
    elm.Dot(open=True).label('$v_o$', loc='right', color=AZUL)
    elm.Dot().at(sale)
    secundario(op.center[0], op.in2[1] - 2.4, nota, fontsize=NOTA_PT)


def problema_14_53(destinos: list[pathlib.Path]) -> None:
    """Pasabanda RLC en serie a diseñar: L y 80 pF en serie, la salida en R, cortes en 10 y 11 kHz."""
    with dibujo() as d:
        x = _filtro_ramas([(elm.Inductor, '$L$'), (elm.Capacitor, '80 pF')], [[(elm.Resistor, '$R$')]])
        _notas(x / 2, ['diseño: $f_1$ = 10 kHz, $f_2$ = 11 kHz'])
    guardar(d, destinos, 'esquema-problema-14-53')


def problema_14_54(destinos: list[pathlib.Path]) -> None:
    """Rechazabanda RLC en serie a diseñar: R en serie y la salida en la rama LC, ω0 = 10 rad/s y Q = 20."""
    with dibujo() as d:
        x = _filtro_ramas([(elm.Resistor, '$R$')], [[(elm.Inductor, '$L$'), (elm.Capacitor, '$C$')]])
        _notas(x / 2, ['diseño: $\\omega_0$ = 10 rad/s, $Q$ = 20'])
    guardar(d, destinos, 'esquema-problema-14-54')


def problema_14_55(destinos: list[pathlib.Path]) -> None:
    """Pasabanda RLC en serie: 25 mH y 0.4 µF en serie, la salida en 10 Ω."""
    with dibujo() as d:
        x = _filtro_ramas([(elm.Inductor, '25 mH'), (elm.Capacitor, '0.4 µF')], [[(elm.Resistor, '10 Ω')]])
        _notas(x / 2, [])
    guardar(d, destinos, 'esquema-problema-14-55')


def problema_14_58(destinos: list[pathlib.Path]) -> None:
    """Rechazabanda RLC en serie: 2 kΩ en serie y la salida en la rama de 0.1 H y 40 pF."""
    with dibujo() as d:
        x = _filtro_ramas([(elm.Resistor, '2 kΩ')], [[(elm.Inductor, '0.1 H'), (elm.Capacitor, '40 pF')]])
        _notas(x / 2, [])
    guardar(d, destinos, 'esquema-problema-14-58')


def problema_14_63(destinos: list[pathlib.Path]) -> None:
    """Pasaaltas inversor a diseñar: 1 µF y Ri en serie a la entrada, Rf en la realimentación."""
    with dibujo() as d:
        _inversor(
            [(elm.Resistor, '$R_i$'), (elm.Capacitor, '1 µF')],
            [(elm.Resistor, '$R_f$')],
            'diseño: $\\mathbf{H}(s) = -100s/(s + 10)$',
        )
    guardar(d, destinos, 'esquema-problema-14-63')


def problema_14_67(destinos: list[pathlib.Path]) -> None:
    """Pasabajas inversor a diseñar: Ri a la entrada, Rf en paralelo con Cf en la realimentación."""
    with dibujo() as d:
        _inversor(
            [(elm.Resistor, '$R_i$')],
            [(elm.Resistor, '$R_f$'), (elm.Capacitor, '$C_f$')],
            'diseño: ganancia 0.25, esquina en 500 Hz',
        )
    guardar(d, destinos, 'esquema-problema-14-67')


def problema_14_68(destinos: list[pathlib.Path]) -> None:
    """Pasaaltas inversor a diseñar: Ri y Ci en serie a la entrada, Rf en la realimentación."""
    with dibujo() as d:
        _inversor(
            [(elm.Resistor, '$R_i$'), (elm.Capacitor, '$C_i$')],
            [(elm.Resistor, '$R_f$')],
            'diseño: ganancia 5, esquina en 200 Hz',
        )
    guardar(d, destinos, 'esquema-problema-14-68')


def problema_14_76(destinos: list[pathlib.Path]) -> None:
    """RLC en paralelo con R = 5 kΩ, L = 10 mH y C = 20 µF, a escalar con Km = 500 y Kf = 10⁵."""
    _paralelo_rlc(
        destinos, 'esquema-problema-14-76', '5 kΩ', '10 mH', '20 µF', ['escala: $K_m$ = 500, $K_f$ = $10^5$']
    )


def problema_14_77(destinos: list[pathlib.Path]) -> None:
    """RLC en serie con R = 10 Ω, ω0 = 40 rad/s y B = 5 rad/s."""
    with dibujo() as d:
        x = _serie('$v_s$', [(elm.Resistor, '10 Ω'), (elm.Inductor, '$L$')], [(elm.Capacitor, '$C$')])
        _notas(x / 2, ['$\\omega_0$ = 40 rad/s, $B$ = 5 rad/s'])
    guardar(d, destinos, 'esquema-problema-14-77')


def problema_14_94(destinos: list[pathlib.Path]) -> None:
    """Pasaaltas RC: 10 pF y 30 pF en serie, la salida en 1.8 kΩ en paralelo con 3.3 kΩ."""
    with dibujo() as d:
        x = _filtro_ramas(
            [(elm.Capacitor, '10 pF'), (elm.Capacitor, '30 pF')],
            [[(elm.Resistor, '1.8 kΩ')], [(elm.Resistor, '3.3 kΩ')]],
            paso=4.0,
        )
        _notas(x / 2, ['la mayor $f_c$ con los cuatro elementos'])
    guardar(d, destinos, 'esquema-problema-14-94')


def problema_14_95(destinos: list[pathlib.Path]) -> None:
    """Antena sintonizada en serie: bobina de 240 µH y 12 Ω, capacitor variable de 40 a 360 pF."""
    with dibujo() as d:
        _serie('$v_s$', [(elm.Resistor, '12 Ω'), (elm.Inductor, '240 µH')], [(elm.CapacitorVar, '40–360 pF')])
        _caja(0.3, ALTO - 1.0, 6.7, ALTO + 1.6, 'bobina', ALTO + 2.2)
    guardar(d, destinos, 'esquema-problema-14-95')


def problema_14_99(destinos: list[pathlib.Path]) -> None:
    """RLC en serie con R = 100 Ω y, en 2 MHz, XL = 300 Ω y XC = 5 kΩ."""
    with dibujo() as d:
        x = _serie(
            '$v_s$',
            [(elm.Resistor, '100 Ω'), (elm.Inductor, '$X_L$ = 300 Ω')],
            [(elm.Capacitor, '$X_C$ = 5 kΩ')],
        )
        _notas(x / 2, ['reactancias en 2 MHz'])
    guardar(d, destinos, 'esquema-problema-14-99')


def problema_14_100(destinos: list[pathlib.Path]) -> None:
    """Pasabajas RC a diseñar: R en serie y la salida en 0.5 µF, esquina en 20 kHz."""
    with dibujo() as d:
        x = _filtro((elm.Resistor, '$R$'), (elm.Capacitor, '0.5 µF'))
        _notas(x / 2, ['pasabajas, $f_c$ = 20 kHz'])
    guardar(d, destinos, 'esquema-problema-14-100')


def problema_14_101(destinos: list[pathlib.Path]) -> None:
    """Pasaaltas RC a diseñar: 10 µF en serie y la salida en R, corte en 15 Hz."""
    with dibujo() as d:
        x = _filtro((elm.Capacitor, '10 µF'), (elm.Resistor, '$R$'))
        _notas(x / 2, ['pasaaltas, $f_c$ = 15 Hz'])
    guardar(d, destinos, 'esquema-problema-14-101')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    for n in (
        *(25, 26, 27, 28, 30, 31, 32, 34, 35, 36, 37, 40, 47, 51, 52),
        *(53, 54, 55, 58, 63, 67, 68, 76, 77, 94, 95, 99, 100, 101),
    ):
        globals()[f'problema_14_{n}'](destinos)


if __name__ == '__main__':
    main()
