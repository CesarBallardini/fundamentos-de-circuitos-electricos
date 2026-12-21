"""Esquemas propios de las respuestas del capítulo 3: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap03 docs/respuestas/img/cap03
"""

import pathlib
import sys

from coursetools.figures.esquemas import NOTA, corriente, dibujo, elm, guardar, nodo, secundario, tierra


def problema_3_82(destinos: list[pathlib.Path]) -> None:
    """La red del problema 3.82, trazada desde su lista de elementos.

    R1 = 2 kΩ (1–2), R2 = 4 kΩ (2–0), R3 = 8 kΩ (3–0), R4 = 6 kΩ (3–4), R5 = 3 kΩ (1–3); 100 V del nodo 4 a tierra
    (+ en 4); 4 A que entran al nodo 1; F1, de 1 a 3, vale 2 veces la corriente iF de la fuente de 0 V VF, puesta
    entre el nodo 5 (sin otra conexión) y tierra; E1, con + en 3 y − en 2, vale 3(v1 − v3).
    """
    alto = 4.5
    x1, x2, x3, x4, x5 = 0, 6, 13, 19, 23.5
    with dibujo() as d:
        elm.Line().right().at((x1, 0)).tox(x4)
        tierra((x1 + x2) / 2, 0)

        # Ramas verticales: IS hacia el nodo 1, R2, R3 y la fuente de 100 V (+ en 4).
        elm.Line().up().at((x1, 0)).length(0.75)
        elm.SourceI().up().label('$I_S$', loc='bot').label('4 A', loc='top')
        elm.Line().up().toy(alto)
        for x, nombre, valor in ((x2, '$R_2$', '4 kΩ'), (x3, '$R_3$', '8 kΩ')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.Resistor().down().label(nombre, loc='bot').label(valor, loc='top')
            elm.Line().down().toy(0)
        elm.Line().up().at((x4, 0)).length(0.75)
        elm.SourceV().up().label('$V_S$', loc='top').label('100 V', loc='bot')
        elm.Line().up().toy(alto)

        # Fila de los nodos: R1 de 1 a 2, E1 de 2 a 3 (+ en 3) y R4 de 3 a 4.
        elm.Line().right().at((x1, alto)).length(1.5)
        elm.Resistor().right().label('$R_1$', loc='bot').label('2 kΩ', loc='top')
        elm.Line().right().tox(x2)
        elm.Line().right().length(2)
        elm.SourceControlledV().right().label('$E_1$', loc='bot').label('$3(v_1 - v_3)$', loc='top', ofst=0.35)
        elm.Line().right().tox(x3)
        elm.Line().right().length(1.5)
        elm.Resistor().right().label('$R_4$', loc='bot').label('6 kΩ', loc='top')
        elm.Line().right().tox(x4)

        # Dos ramas por arriba entre 1 y 3: R5 y F1 (corriente de 1 hacia 3).
        for y, rama in ((alto + 3, 'R5'), (alto + 6, 'F1')):
            elm.Line().up().at((x1, alto)).toy(y)
            elm.Line().right().length((x3 - x1 - 3) / 2)
            if rama == 'R5':
                elm.Resistor().right().label('$R_5$', loc='bot').label('3 kΩ', loc='top')
            else:
                elm.SourceControlledI().right().label('$F_1$', loc='bot').label('$2\\,i_F$', loc='top')
            elm.Line().right().tox(x3)
            elm.Line().down().toy(alto)
        for x, nombre in ((x1, '1'), (x2, '2'), (x3, '3'), (x4, '4')):
            nodo((x, alto), nombre, loc='left' if x == x1 else 'top', ofst=(0.45, 0.1) if x == x3 else None)

        # La fuente de 0 V que mide iF, entre el nodo 5 (sin otra conexión) y tierra.
        elm.Line().down().at((x5, alto)).length(1.25)
        elm.SourceV().down().reverse().label('$V_F$', loc='bot').label('0 V', loc='top')
        elm.Line().down().toy(0)
        tierra(x5, 0, rotulo=None)
        corriente(d, (x5, alto - 0.1), 'down', '$i_F$', loc='bot')
        nodo((x5, alto), '5', abierto=True, ofst=None)
    guardar(d, destinos, 'esquema-problema-3-82')


def problema_3_85(destinos: list[pathlib.Path]) -> None:
    """El amplificador de audio del problema 3.85: una fuente con 9 Ω de resistencia interna y el altavoz RL."""
    alto = 4
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(0.5)
        elm.SourceV().up().label('$v_s$', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().length(0.5)
        elm.Resistor().right().label('$R_i$', loc='bot').label('9 Ω', loc='top')
        elm.Line().right().tox(7)
        elm.Line().down().length(0.5)
        elm.Resistor().down().label('$R_L$', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().left().tox(0)

        # El recuadro de trazos encierra el amplificador; el altavoz queda a la derecha.
        x0, x1, y0, y1 = -2.2, 4.6, -0.6, alto + 1.4
        for desde, hasta in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
            elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)
        secundario((x0 + x1) / 2, y1 + 0.5, 'amplificador', fontsize=18)
        secundario(8.4, alto / 2 - 1, 'altavoz', fontsize=18)
    guardar(d, destinos, 'esquema-problema-3-85')


def problema_3_83(destinos: list[pathlib.Path]) -> None:
    """La red del problema 3.83, trazada desde su lista de elementos.

    20 V del nodo 1 a tierra; R1 = 20 Ω de 1 a 2; R2 = 50 Ω de 2 a tierra; R3 = 70 Ω de 2 a 3; R4 = 30 Ω de 3 a
    tierra; una fuente de 2 A que saca corriente del nodo 2 hacia tierra.
    """
    alto = 4.5
    x1, x2, xi, x3 = 0, 6, 10, 16
    with dibujo() as d:
        elm.Line().right().at((x1, 0)).tox(x3)
        tierra((x1 + x2) / 2, 0)

        # Ramas verticales: la fuente de 20 V (+ en 1), R2, la fuente de 2 A hacia abajo y R4.
        elm.Line().up().at((x1, 0)).length(0.75)
        elm.SourceV().up().label('$V_S$', loc='bot').label('20 V', loc='top')
        elm.Line().up().toy(alto)
        for x, nombre, valor in ((x2, '$R_2$', '50 Ω'), (x3, '$R_4$', '30 Ω')):
            elm.Line().down().at((x, alto)).length(0.75)
            elm.Resistor().down().label(nombre, loc='bot').label(valor, loc='top')
            elm.Line().down().toy(0)
        elm.Line().down().at((xi, alto)).length(0.75)
        elm.SourceI().down().label('$I_S$', loc='bot').label('2 A', loc='top')
        elm.Line().down().toy(0)

        # Fila superior: R1 entre 1 y 2, el conductor del nodo 2 y R3 entre 2 y 3.
        elm.Line().right().at((x1, alto)).length(1)
        elm.Resistor().right().label('$R_1$', loc='bot').label('20 Ω', loc='top')
        elm.Line().right().tox(xi)
        elm.Line().right().length(0.75)
        elm.Resistor().right().label('$R_3$', loc='bot').label('70 Ω', loc='top')
        elm.Line().right().tox(x3)
        for x, nombre in ((x1, '1'), (x2, '2'), (x3, '3')):
            nodo((x, alto), nombre, ofst=None)
    guardar(d, destinos, 'esquema-problema-3-83')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_3_82(destinos)
    problema_3_83(destinos)
    problema_3_85(destinos)


if __name__ == '__main__':
    main()
