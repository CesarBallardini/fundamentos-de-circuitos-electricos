"""Esquemas propios de las respuestas del capítulo 2: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap02 docs/respuestas/img/cap02
"""

import pathlib
import sys

from coursetools.figures.esquemas import NOTA, corriente, dibujo, elm, guardar, nodo, secundario

NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes


def _recuadro(x0: float, x1: float, y0: float, y1: float, texto: str, centro: tuple[float, float]) -> None:
    """Un recuadro de trazos de (x0, y0) a (x1, y1) con su texto gris centrado en centro (fuera de los conductores)."""
    esquinas = ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))
    for desde, hasta in zip(esquinas, esquinas[1:], strict=False):
        elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)
    secundario(centro[0], centro[1], texto, fontsize=NOTA_PT)


def _medidor(x: float, alto: float, arriba: float, rm: str) -> None:
    """Rama vertical del medidor en x, desde (x, alto) hasta el conductor inferior: Rm y un amperímetro ideal.

    Deja arriba unidades de conductor recto sobre Rm, para la flecha de corriente que se dibuja aparte.
    """
    elm.Line().down().at((x, alto)).length(arriba)
    elm.Resistor().down().label('$R_m$', loc='bot').label(rm, loc='top')
    elm.MeterA().down().length(2)
    elm.Line().down().toy(0)


def problema_2_60(destinos: list[pathlib.Path]) -> None:
    """La batería de 100 V del problema 2.60 con las tres lámparas del 2.59 en paralelo, dibujadas como resistores."""
    alto = 5.0
    xs = (5.0, 9.5, 14.0)
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1)
        elm.SourceV().up().label('100 V', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xs[-1])
        elm.Line().left().at((xs[-1], 0)).tox(0)
        for x, potencia, rotulo in zip(xs, ('30 W', '40 W', '50 W'), ('30', '40', '50'), strict=True):
            elm.Line().down().at((x, alto)).length(1.25)
            elm.Resistor().down().label(potencia, loc='bot')
            elm.Line().down().toy(0)
            corriente(d, (x, alto - 0.15), 'down', f'$I_{{{rotulo}}}$', loc='bot')
        nodo((xs[0], alto), 'n')
        secundario(9.5, -1.0, 'lámparas', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-2-60')


def problema_2_63(destinos: list[pathlib.Path]) -> None:
    """El amperímetro del problema 2.63: medidor de 100 Ω y 2 mA con el resistor en derivación, alimentado con 5 A."""
    alto, xm, xd = 7.5, 6.0, 12.5
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(2)
        elm.SourceI().up().label('5 A', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().tox(xd)
        elm.Line().left().at((xd, 0)).tox(0)

        _medidor(xm, alto, 1.5, '100 Ω')
        corriente(d, (xm, alto - 0.15), 'down', '$I_m$ = 2 mA', loc='bot')
        _recuadro(xm - 2.0, xm + 1.8, 0.5, alto - 1.3, 'medidor', (xm + 3.4, 3.4))

        elm.Line().down().at((xd, alto)).length(1.5)
        elm.Resistor().down().label('$R_d$', loc='top')
        elm.Line().down().toy(0)
        corriente(d, (xd, alto - 0.15), 'down', '$I_d$', loc='bot')
        secundario(xd + 2.2, 4.5, '(derivación)', fontsize=NOTA_PT)
        nodo((xm, alto), 'n')
    guardar(d, destinos, 'esquema-problema-2-63')


def _voltimetro(rm: str, ife: str, nombre: str, destinos: list[pathlib.Path]) -> None:
    """Fuente de 50 V, resistor en serie Rn y medidor (Rm y amperímetro ideal) recorridos por la corriente Ife."""
    alto, x = 6.5, 10.5
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.75)
        elm.SourceV().up().label('50 V', loc='top')
        elm.Line().up().toy(alto)
        elm.Line().right().length(1.0)
        elm.Resistor().right().label('$R_n$', loc='top')
        elm.Line().right().tox(x)
        elm.Line().left().at((x, 0)).tox(0)
        _medidor(x, alto, 0.75, rm)
        corriente(d, (5.0, alto), 'right', f'$I_{{fe}}$ = {ife}', loc='bot')
        _recuadro(x - 3.0, x + 1.8, 0.5, alto - 0.4, 'medidor', (x + 3.3, alto / 2))
        nodo((0, alto), 't')
        nodo((x, alto), 'm')
    guardar(d, destinos, nombre)


def problema_2_65(destinos: list[pathlib.Path]) -> None:
    """El voltímetro del problema 2.65: medidor de 1 kΩ y 10 mA con el resistor en serie Rn, sobre 50 V."""
    _voltimetro('1 kΩ', '10 mA', 'esquema-problema-2-65', destinos)


def problema_2_66(destinos: list[pathlib.Path]) -> None:
    """El voltímetro del problema 2.66: 20 kΩ/V con 10 V de escala (200 kΩ, 50 μA) y el resistor en serie Rn."""
    _voltimetro('200 kΩ', '50 μA', 'esquema-problema-2-66', destinos)


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_2_60(destinos)
    problema_2_63(destinos)
    problema_2_65(destinos)
    problema_2_66(destinos)


if __name__ == '__main__':
    main()
