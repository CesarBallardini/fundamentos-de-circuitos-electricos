"""Esquemas propios del capítulo 6: la unidad de un banco a 50 Hz, el banco de 33 kV, el contactor y el Rogowski.

También la fuente que alimenta un solo capacitor o inductor, de los ejemplos y problemas de práctica 6.2, 6.3, 6.8
y 6.9.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap06 slides/img/cap06 docs/apuntes/img/cap06
"""

import pathlib
import sys

from coursetools.figures.esquemas import AZUL, NOTA, corriente, dibujo, elm, guardar, nodo, secundario


def unidad_banco(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 6.2: una unidad de 5 µF entre fase y neutro de una red de 13.2 kV, 50 Hz."""
    x1, alto = 6, 6
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        red = elm.SourceSin().up().label('$v = V_m\\cos\\omega t$', loc='top').label(('−', '', '+'), loc='bot')
        secundario(red.center[0] - 2.0, red.center[1] - 0.9, 'red de 13.2 kV')
        secundario(red.center[0] - 2.0, red.center[1] - 1.5, '50 Hz')
        elm.Line().up().toy(alto)
        nodo((0, alto), 'fase', loc='top', ofst=(0, 0.1))
        elm.Line().right().at((0, alto)).tox(x1)
        corriente(d, (1.4, alto), 'right')
        elm.Line().down().length(1.5)
        unidad = elm.Capacitor().down().label('$C = 5$ µF', loc='top').label(('+', '$v$', '−'), loc='bot', color=AZUL)
        secundario(unidad.center[0] - 2.4, unidad.center[1] - 0.9, 'unidad del banco')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        nodo((0, 0), 'neutro', loc='bot', ofst=(0, -0.1))
    guardar(d, destinos, 'esquema-unidad-banco')


def banco_desbalance(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 6.3: una fase del banco, con los grupos A y B de cuatro unidades en serie."""
    paso = 1.4
    ancho = 4.2
    with dibujo() as d:
        ys = [-paso * k for k in range(4)]
        x = 1.5
        elm.Line().right().at((0, 0)).tox(x)
        nodo((0, 0), 'fase', loc='left', ofst=(-0.1, 0))
        for grupo, signo in (('A', 'v_A'), ('B', 'v_B')):
            x_fin = x + ancho
            elm.Line().down().at((x, 0)).toy(ys[-1])
            elm.Line().down().at((x_fin, 0)).toy(ys[-1])
            for k, y in enumerate(ys):
                elm.Fuse().right().at((x, y)).length(2)
                elm.Capacitor().right().tox(x_fin).label('5 µF' if k == 0 else '', loc='top', fontsize=16)
            secundario(x + ancho / 2, ys[-1] - 1.0, f'grupo {grupo}')
            elm.Gap().at((x, 1.7)).to((x_fin, 1.7)).label(('+', f'${signo}$', '−'), loc='bot', color=AZUL)
            elm.Line().right().at((x_fin, 0)).length(1.5)
            x = x_fin + 1.5
        nodo((x, 0), 'neutro', loc='right', ofst=(0.1, 0))
        secundario(1.5 + 1.0, 0.8, 'fusible')
    guardar(d, destinos, 'esquema-banco-desbalance')


def bobina_contactor(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 6.4: batería de 110 V, contacto, bobina (R_w y L) y diodo de rueda libre."""
    alto = 7
    xd, xb = 6, 9
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(2)
        elm.Battery().up().reverse().label('110 V', loc='top').label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(alto)
        elm.Switch().right().label('contacto', loc='top', **NOTA)
        elm.Line().right().tox(xb)
        corriente(d, (xd + 0.6, alto), 'right')
        elm.Line().down().at((xb, alto)).length(0.5)
        rw = elm.Resistor().down().label('$R_w = 220$ Ω', loc='bot')
        elm.Inductor().down().label('$L = 1.5$ H', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        secundario(xb + 1.3, rw.end[1], 'bobina')
        elm.Dot().at((xd, alto))
        elm.Dot().at((xd, 0))
        elm.Line().up().at((xd, 0)).length(2)
        diodo = elm.Diode().up().length(3)
        secundario(diodo.center[0] - 1.6, diodo.center[1] + 0.3, 'diodo de')
        secundario(diodo.center[0] - 1.6, diodo.center[1] - 0.3, 'rueda libre')
        elm.Line().up().toy(alto)
    guardar(d, destinos, 'esquema-bobina-contactor')


def integrador_rogowski(destinos: list[pathlib.Path]) -> None:
    """El ejemplo original de la sección 6.6.1: la bobina de Rogowski y el integrador con C y, en c), R_f."""
    with dibujo() as d:
        piso, y_in = 0, 4.5
        bobina = elm.SourceV().up().at((0, piso)).label('$v = M\\,di/dt$', loc='top')
        secundario(bobina.center[0] - 2.4, bobina.center[1] - 1.0, 'bobina de Rogowski')
        elm.Line().up().toy(y_in)
        elm.Resistor().right().label('$R = 40$ kΩ', loc='top')
        elm.Line().right().length(0.8)
        a = d.here
        nodo(a, '$a$', loc='bot', ofst=(0.3, -0.05))
        op = elm.Opamp(leads=True).right().at((a[0] + 0.8, a[1])).anchor('in1')
        elm.Line().right().at(a).tox(op.in1[0])
        elm.Line().left().at(op.in2).length(0.4)
        elm.Line().down().toy(piso)
        elm.Ground()
        elm.Line().right().at((0, piso)).tox(op.in2[0] - 0.4)

        # Retroalimentación: C, y por arriba R_f (en trazos: sólo en la parte c).
        salida_x = op.out[0] + 0.6
        y_c, y_r = a[1] + 2.2, a[1] + 4.4
        elm.Dot().at((a[0], y_c))
        elm.Line().up().at(a).toy(y_r)
        elm.Capacitor().right().at((a[0], y_c)).tox(salida_x).label('$C = 100$ nF')
        rf = elm.Resistor().right().at((a[0], y_r)).tox(salida_x).linestyle('--')
        rf.label('$R_f = 10$ MΩ')
        secundario(rf.center[0], y_r - 0.75, 'sólo en c)')
        elm.Line().down().at((salida_x, y_r)).toy(op.out[1])
        elm.Dot().at((salida_x, y_c))
        elm.Line().right().at(op.out).tox(salida_x + 1.4)
        elm.Dot(open=True).label('$v_o$', loc='right', fontsize=22)
    guardar(d, destinos, 'esquema-integrador-rogowski')


def fuente_y_elemento(
    destinos: list[pathlib.Path],
    nombre: str,
    fuente: str,
    rotulo: str,
    elemento: str,
    valor: str,
    nota: str = '',
) -> None:
    """Una fuente (+ o flecha arriba) que alimenta un capacitor o un inductor, con v (+ arriba) e i hacia abajo.

    fuente es 'sen' (tensión senoidal), 'v' (tensión) o 'i' (corriente); elemento es 'C' o 'L'. Con una fuente de
    tensión se dibuja la corriente i del elemento; con una de corriente, la flecha de la fuente ya la indica.
    nota es un texto secundario debajo del elemento, como la corriente inicial.
    """
    simbolos = {'sen': elm.SourceSin, 'v': elm.SourceV, 'i': elm.SourceI}
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1)
        f = simbolos[fuente]().up().label(rotulo, loc='top')
        if fuente == 'sen':  # el símbolo de la fuente senoidal no trae la polaridad
            f.label(('−', '', '+'), loc='bot')
        elm.Line().up().toy(5)
        elm.Line().right().length(4)
        elm.Line().down().length(1)
        cuerpo = elm.Capacitor() if elemento == 'C' else elm.Inductor()
        cuerpo.down().label(valor, loc='bot', ofst=0.3).label(('+', '$v$', '−'), loc='top', color=AZUL)
        if fuente != 'i':
            corriente(d, (4, 4.8), 'down', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)
        if nota:
            secundario(2, -0.8, nota)
    guardar(d, destinos, nombre)


# Ejemplos y problemas de práctica con un solo elemento: (nombre, fuente, rótulo, elemento, valor, nota).
FUENTE_Y_ELEMENTO = [
    ('esquema-capacitor-5uf-coseno', 'sen', '$v = 10\\cos 6000t$ V', 'C', '5 µF', ''),
    ('esquema-capacitor-2uf-exponencial', 'i', '$i = 6e^{-3000t}$ mA', 'C', '2 µF', 'descargado en $t = 0$'),
    ('esquema-inductor-0-1h', 'i', '$i = 10te^{-5t}$ A', 'L', '0.1 H', ''),
    ('esquema-inductor-5h', 'v', '$v = 30t^2$ V', 'L', '5 H', '$i(0) = 0$'),
    ('esquema-capacitor-10uf-seno', 'sen', '$v = 50\\,\\mathrm{sen}\\,2000t$ V', 'C', '10 µF', ''),
    ('esquema-capacitor-100uf', 'i', '$i = 50\\,\\mathrm{sen}\\,120\\pi t$ mA', 'C', '100 µF', '$v(0) = 0$'),
    ('esquema-inductor-1mh', 'i', '$i = 20\\cos 100t$ mA', 'L', '1 mH', ''),
    ('esquema-inductor-2h', 'v', '$v = 10(1 - t)$ V', 'L', '2 H', '$i(0) = 2$ A'),
]


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    unidad_banco(destinos)
    banco_desbalance(destinos)
    bobina_contactor(destinos)
    integrador_rogowski(destinos)
    for nombre, fuente, rotulo, elemento, valor, nota in FUENTE_Y_ELEMENTO:
        fuente_y_elemento(destinos, nombre, fuente, rotulo, elemento, valor, nota)


if __name__ == '__main__':
    main()
