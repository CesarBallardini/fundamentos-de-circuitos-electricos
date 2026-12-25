"""Esquemas propios de las respuestas del capítulo 11: los problemas que dan su circuito sin figura.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap11 docs/respuestas/img/cap11
"""

import pathlib
import sys

from coursetools.figures.esquemas import NOTA, corriente, dibujo, elm, guardar, secundario

ALTO = 4.0
NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes


def _fuente(x: float, rotulo: str) -> None:
    """Fuente de tensión (+ arriba) de (x, 0) a (x, ALTO), con su rótulo a la izquierda."""
    elm.Line().up().at((x, 0)).length(0.5)
    elm.SourceV().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(ALTO)


def _rama(x: float, elemento: type[elm.Element], rotulo: str) -> None:
    """Un elemento vertical de (x, ALTO) a (x, 0), con su rótulo a la derecha y tramos de conductor."""
    elm.Line().down().at((x, ALTO)).length(0.5)
    elemento().down().label(rotulo, loc='bot')
    elm.Line().down().toy(0)


def _caja(esquinas: tuple[tuple[float, float], ...]) -> None:
    """Rectángulo de trazos que agrupa los elementos de un dispositivo."""
    for desde, hasta in zip(esquinas, esquinas[1:], strict=False):
        elm.Line().at(desde).to(hasta).color(NOTA['color']).linestyle('--').linewidth(1.2)


def problema_11_3(destinos: list[pathlib.Path]) -> None:
    """La carga de 60 Ω en paralelo con 90 µF, alimentada por vs = 40 cos 2000t V."""
    with dibujo() as d:
        _fuente(0, '$v_s$')
        elm.Line().right().at((0, ALTO)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        _rama(4, elm.Resistor, '60 Ω')
        _rama(8, elm.Capacitor, '90 µF')
        elm.Dot().at((4, ALTO))
        elm.Dot().at((4, 0))
        corriente(d, (1.2, ALTO), 'right', '$i$')
        _caja(((3.0, -0.5), (10.2, -0.5), (10.2, ALTO + 0.5), (3.0, ALTO + 0.5), (3.0, -0.5)))
        secundario(6.6, ALTO + 1.0, 'carga', fontsize=NOTA_PT)
        secundario(5.0, -1.4, '$v_s = 40\\cos 2000t$ V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-3')


def problema_11_39(destinos: list[pathlib.Path]) -> None:
    """El motor 4.2 + j3.6 Ω con la fuente de 220 V rms a 60 Hz y el capacitor C en paralelo del inciso b)."""
    alto = 6.0
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        elm.SourceV().up().label('220 V rms', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        elm.Line().right().at((0, alto)).tox(8)
        elm.Line().right().at((0, 0)).tox(8)
        elm.Line().down().at((4, alto)).length(0.5)
        elm.Resistor().down().length(2.5).label('4.2 Ω', loc='bot')
        elm.Inductor().down().length(2.5).label('$j3.6$ Ω', loc='bot')
        elm.Line().down().toy(0)
        elm.Line().down().at((8, alto)).length(1.5)
        elm.Capacitor().down().length(3).label('$C$', loc='bot')
        elm.Line().down().toy(0)
        elm.Dot().at((4, alto))
        elm.Dot().at((4, 0))
        corriente(d, (1.2, alto), 'right', '$I$')
        _caja(((3.1, 0.3), (6.3, 0.3), (6.3, alto - 0.3), (3.1, alto - 0.3), (3.1, 0.3)))
        secundario(4.7, alto + 0.6, 'motor', fontsize=NOTA_PT)
        secundario(7.6, alto + 0.6, 'inciso b)', fontsize=NOTA_PT)
        secundario(4.0, -1.0, '60 Hz', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-39')


def _cargas(alto: float, x_fuente: float, fuente: str, ramas: list[tuple[float, type[elm.Element], str]]) -> None:
    """Fuente a la izquierda y ramas verticales en paralelo, con los conductores de arriba y de abajo."""
    x_fin = ramas[-1][0]
    elm.Line().up().at((x_fuente, 0)).length(alto / 2 - 1.5)
    elm.SourceV().up().label(fuente, loc='top', ofst=0.3)
    elm.Line().up().toy(alto)
    elm.Line().right().at((x_fuente, alto)).tox(x_fin)
    elm.Line().right().at((x_fuente, 0)).tox(x_fin)
    for x, clase, rotulo in ramas:
        elm.Line().down().at((x, alto)).length(alto / 2 - 1.5)
        clase().down().label(rotulo, loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
    for x, _, _ in ramas[:-1]:
        elm.Dot().at((x, alto))
        elm.Dot().at((x, 0))


def problema_11_71(destinos: list[pathlib.Path]) -> None:
    """Tres cargas en paralelo con la fuente de 120∠0° V rms, dadas por sus potencias."""
    alto = 6.0
    with dibujo() as d:
        _cargas(
            alto,
            0,
            '120∠0° V rms',
            [(5, elm.ResistorIEC, '1'), (9, elm.ResistorIEC, '2'), (13, elm.ResistorIEC, '3')],
        )
        corriente(d, (1.2, alto), 'right', '$I$')
        secundario(7.5, -1.0, '1: 60 kVAR, fp 0.85 atrasado', fontsize=NOTA_PT)
        secundario(7.5, -2.0, '2: 90 kW, 50 kVAR adelantada', fontsize=NOTA_PT)
        secundario(7.5, -3.0, '3: 100 kW, fp 1', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-71')


def problema_11_72(destinos: list[pathlib.Path]) -> None:
    """Dos cargas en paralelo a 120 V rms y 60 Hz, y el elemento en paralelo del inciso b)."""
    alto = 6.0
    with dibujo() as d:
        _cargas(
            alto, 0, '120 V rms', [(5, elm.ResistorIEC, '1'), (9, elm.ResistorIEC, '2'), (13, elm.Capacitor, '$C$')]
        )
        corriente(d, (1.2, alto), 'right', '$I$')
        secundario(12.6, alto + 0.6, 'inciso b)', fontsize=NOTA_PT)
        secundario(6.5, -1.0, '60 Hz; 1 y 2 juntas: 2.4 kW, fp 0.8 atrasado', fontsize=NOTA_PT)
        secundario(6.5, -2.0, '1: 1.5 kW, fp 0.707 atrasado', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-72')


def problema_11_82(destinos: list[pathlib.Path]) -> None:
    """Calefactor y motor de inducción en paralelo a 240 V rms y 60 Hz, y el capacitor del inciso d)."""
    alto = 6.0
    with dibujo() as d:
        _cargas(
            alto,
            0,
            '240 V rms',
            [(5, elm.ResistorIEC, 'calefactor'), (11, elm.ResistorIEC, 'motor'), (16, elm.Capacitor, '$C$')],
        )
        corriente(d, (1.2, alto), 'right', '$I$')
        secundario(15.6, alto + 0.6, 'inciso d)', fontsize=NOTA_PT)
        secundario(8.0, -1.0, '60 Hz; calefactor: 5 kW', fontsize=NOTA_PT)
        secundario(8.0, -2.0, 'motor: 30 kVA, fp 0.82', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-82')


def problema_11_96(destinos: list[pathlib.Path]) -> None:
    """El amplificador como fuente de 146 V en vacío con 40 + j8 Ω en serie, y la carga ZL en sus bornes."""
    alto = 6.0
    with dibujo() as d:
        elm.Line().up().at((0, 0)).length(1.5)
        elm.SourceSin().up().label('146 V', loc='top', ofst=0.3)
        elm.Line().up().toy(alto)
        elm.Resistor().right().label('40 Ω', loc='top')
        elm.Inductor().right().label('$j8$ Ω', loc='top')
        elm.Line().right().tox(9)
        elm.Line().right().at((0, 0)).tox(9)
        elm.Line().right().at((9, alto)).tox(12)
        elm.Line().right().at((9, 0)).tox(12)
        elm.Dot(open=True).at((9, alto))
        elm.Dot(open=True).at((9, 0))
        elm.Line().down().at((12, alto)).length(1.5)
        elm.ResistorIEC().down().length(3).label('$\\mathbf{Z}_L$', loc='bot', ofst=0.3)
        elm.Line().down().toy(0)
        _caja(((-3.0, -0.5), (9.0, -0.5), (9.0, alto + 1.4), (-3.0, alto + 1.4), (-3.0, -0.5)))
        secundario(3.0, -1.2, 'amplificador', fontsize=NOTA_PT)
        secundario(12.0, -1.2, 'carga', fontsize=NOTA_PT)
        secundario(5.0, -2.2, '300 Hz', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-11-96')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problema_11_3(destinos)
    problema_11_39(destinos)
    problema_11_71(destinos)
    problema_11_72(destinos)
    problema_11_82(destinos)
    problema_11_96(destinos)


if __name__ == '__main__':
    main()
