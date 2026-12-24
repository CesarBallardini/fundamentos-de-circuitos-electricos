"""Esquemas propios de las respuestas del capítulo 8: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap08 docs/respuestas/img/cap08
"""

import pathlib
import sys

from coursetools.figures.esquemas import AZUL, corriente, dibujo, elm, guardar, secundario

ALTO = 4.0
ANCHO = 6.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes


def _serie_sin_fuente(
    destinos: list[pathlib.Path], nombre: str, resistencia: str, inductancia: str, capacitancia: str
) -> None:
    """Un lazo RLC serie sin fuente: C a la izquierda (v, + arriba), R arriba, L a la derecha; i horaria."""
    with dibujo() as d:
        elm.Capacitor().up().at((0, 0)).toy(ALTO).label(capacitancia, loc='top').label(
            ('−', '$v$', '+'), loc='bot', color=AZUL
        )
        elm.Line().right().length(0.75)
        elm.Resistor().right().label(resistencia, loc='top')
        elm.Line().right().tox(ANCHO)
        elm.Inductor().down().label(inductancia, loc='bot').toy(0)
        elm.Line().left().tox(0)
        corriente(d, (ANCHO - 1.4, ALTO), 'right', '$i$')
        secundario(ANCHO / 2, -1.0, 'RLC en serie', fontsize=NOTA_PT)
    guardar(d, destinos, nombre)


def problema_8_7(destinos: list[pathlib.Path]) -> None:
    """El lazo RLC serie de 10 kΩ, 0.1 mH y 10 µF."""
    _serie_sin_fuente(destinos, 'esquema-problema-8-7', '10 kΩ', '0.1 mH', '10 µF')


def problema_8_12(destinos: list[pathlib.Path]) -> None:
    """El lazo RLC serie de 20 Ω y 0.6 H, con la capacitancia C por elegir."""
    _serie_sin_fuente(destinos, 'esquema-problema-8-12', '20 Ω', '0.6 H', '$C$')


def problema_8_22(destinos: list[pathlib.Path]) -> None:
    """El RLC paralelo de 2 kΩ, con L y C por elegir: tres ramas entre la línea superior y la inferior."""
    paso = 3.0
    with dibujo() as d:
        elm.Resistor().down().at((0, ALTO)).toy(0).label('2 kΩ', loc='top').label(
            ('+', '$v$', '−'), loc='bot', color=AZUL
        )
        elm.Inductor().down().at((paso, ALTO)).toy(0).label('$L$', loc='bot')
        elm.Capacitor().down().at((2 * paso, ALTO)).toy(0).label('$C$', loc='bot')
        elm.Line().right().at((0, ALTO)).tox(2 * paso)
        elm.Line().right().at((0, 0)).tox(2 * paso)
        elm.Dot().at((paso, ALTO))
        elm.Dot().at((paso, 0))
        secundario(paso, -1.0, 'RLC en paralelo', fontsize=NOTA_PT)
        secundario(paso, -1.8, '$s^2 + 100s + 10^6 = 0$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-8-22')


def _paralelo(destinos: list[pathlib.Path], nombre: str, ramas: list[tuple[str, str]], notas: list[str]) -> None:
    """Un RLC paralelo sin fuente: tres ramas verticales entre la línea superior y la inferior, de izquierda a derecha.

    ramas: (tipo, rótulo) con tipo 'R', 'L' o 'C'; la tensión v (+ arriba) va junto a la primera rama.
    """
    paso = 3.0
    elementos = {'R': elm.Resistor, 'L': elm.Inductor, 'C': elm.Capacitor}
    with dibujo() as d:
        for k, (tipo, rotulo) in enumerate(ramas):
            rama = elementos[tipo]().down().at((k * paso, ALTO)).toy(0)
            if k == 0:
                rama.label(rotulo, loc='top').label(('+', '$v$', '−'), loc='bot', color=AZUL)
            else:
                rama.label(rotulo, loc='bot')
        fin = (len(ramas) - 1) * paso
        elm.Line().right().at((0, ALTO)).tox(fin)
        elm.Line().right().at((0, 0)).tox(fin)
        for k in range(1, len(ramas) - 1):
            elm.Dot().at((k * paso, ALTO))
            elm.Dot().at((k * paso, 0))
        for k, texto in enumerate(notas):
            secundario(fin / 2, -1.0 - 0.8 * k, texto, fontsize=NOTA_PT)
    guardar(d, destinos, nombre)


def problema_8_44(destinos: list[pathlib.Path]) -> None:
    """El lazo RLC serie de 1 kΩ, 1 H y 10 nF."""
    _serie_sin_fuente(destinos, 'esquema-problema-8-44', '1 kΩ', '1 H', '10 nF')


def problema_8_79(destinos: list[pathlib.Path]) -> None:
    """La carga de 12 Ω en paralelo con 250 mH y el capacitor C que se le agrega."""
    _paralelo(
        destinos,
        'esquema-problema-8-79',
        [('R', '12 Ω'), ('L', '250 mH'), ('C', '$C$')],
        ['carga: 12 Ω en paralelo con 250 mH', 'C: el capacitor que se agrega'],
    )


def problema_8_80(destinos: list[pathlib.Path]) -> None:
    """El lazo RLC serie de 50 kΩ, con L y C por elegir."""
    _serie_sin_fuente(destinos, 'esquema-problema-8-80', '50 kΩ', '$L$', '$C$')


def problema_8_81(destinos: list[pathlib.Path]) -> None:
    """El RLC paralelo de 200 Ω, con L y C por elegir; v es la tensión del resistor."""
    _paralelo(destinos, 'esquema-problema-8-81', [('R', '200 Ω'), ('L', '$L$'), ('C', '$C$')], ['RLC en paralelo'])


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_8_7(destinos)
    problema_8_12(destinos)
    problema_8_22(destinos)
    problema_8_44(destinos)
    problema_8_79(destinos)
    problema_8_80(destinos)
    problema_8_81(destinos)


if __name__ == '__main__':
    main()
