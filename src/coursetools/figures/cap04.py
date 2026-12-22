"""Esquemas propios del capítulo 4: los circuitos de los cuatro ejemplos originales de los apuntes.

Superposición con dos generadores, reducción de una escalera por transformación de fuentes, la barra de carga
alimentada por dos generadores (Thevenin y Norton) y el puente casi equilibrado.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.cap04 slides/img/cap04 docs/apuntes/img/cap04
"""

import pathlib
import sys

from coursetools.figures.esquemas import AZUL, TEXTO_2, corriente, dibujo, elm, guardar, tierra

NODO = {'loc': 'bot', 'color': AZUL, 'fontsize': 24, 'ofst': (0.35, 0.1)}
SECUNDARIO = {'color': TEXTO_2, 'fontsize': 16}


def dos_generadores(destinos: list[pathlib.Path]) -> None:
    """Sección 4.3: G1 y G2 inyectan 10 A y 5 A en las barras 1 y 2; tres líneas y una carga de 5 Ω en la barra 3."""
    piso = -5
    with dibujo() as d:
        b1 = elm.Dot(color=AZUL).at((0, 0)).label('1', **NODO)
        elm.Line().right().length(1.5)
        elm.Resistor().right().label('$1\\,\\Omega$')
        elm.Line().right().length(0.5)
        b2 = elm.Dot(color=AZUL).label('2', **NODO)
        elm.Line().right().length(1.5)
        elm.Resistor().right().label('$2\\,\\Omega$')
        elm.Line().right().length(0.5)
        b3 = elm.Dot(color=AZUL).label('3', **NODO)
        corriente(d, (0.3, 0), 'right', '$i_{12}$')
        corriente(d, (b2.center[0] + 0.3, 0), 'right', '$i_{23}$')

        # La línea 1-3 pasa por arriba.
        elm.Line().up().at(b1.center).length(2.2)
        elm.Line().right().length(3)
        elm.Resistor().right().label('$2\\,\\Omega$')
        elm.Line().right().tox(b3.center)
        elm.Line().down().toy(b3.center)
        corriente(d, (1, 2.2), 'right', '$i_{13}$')
        elm.Label().at((b2.center[0] - 2.4, 1.15)).label('líneas', **SECUNDARIO)

        elm.Line().right().at((0, piso)).tox(b3.center)
        tierra(b2.center[0] - 1.6, piso, x_rotulo=b2.center[0] - 1)

        # Generadores como fuentes de corriente que inyectan hacia las barras; carga en la barra 3.
        for barra, nombre, valor in ((b1, 'G1', '$I_1 = 10$ A'), (b2, 'G2', '$I_2 = 5$ A')):
            elm.Line().up().at((barra.center[0], piso)).length(1)
            fuente = elm.SourceI().up().label(valor, loc='bot')
            elm.Label().at((fuente.center[0] - 0.95, fuente.center[1])).label(nombre, **SECUNDARIO)
            elm.Line().up().toy(barra.center)
        elm.Line().down().at(b3.center).length(1)
        carga = elm.Resistor().down().label('$5\\,\\Omega$', loc='bot')
        elm.Label().at((carga.center[0] - 0.95, carga.center[1])).label('carga', **SECUNDARIO)
        elm.Line().down().toy(piso)
    guardar(d, destinos, 'esquema-dos-generadores')


def escalera(destinos: list[pathlib.Path]) -> None:
    """Sección 4.4: 36 V con 6 Ω, 12 Ω en A, 2 Ω de A a B, fuente de 3 A hacia B y carga de 12 Ω con v_B."""
    piso = -4.5
    with dibujo() as d:
        elm.Line().up().at((0, piso)).length(0.75)
        elm.SourceV().up().label('36 V', loc='bot')
        elm.Line().up().toy(0)
        elm.Resistor().right().label('$6\\,\\Omega$')
        a = elm.Dot(color=AZUL).label('$A$', **NODO)
        elm.Resistor().right().label('$2\\,\\Omega$')
        b = elm.Dot(color=AZUL).label('$B$', **NODO)
        elm.Line().right().length(3)
        elm.Line().down().length(0.75)
        carga = elm.Resistor().down().label('$12\\,\\Omega$', loc='bot').label(('+', '$v_B$', '−'), color=AZUL)
        elm.Label().at((carga.center[0] + 1.0, carga.center[1] - 0.95)).label('carga', **SECUNDARIO)
        elm.Line().down().toy(piso)
        elm.Line().left().tox(0)

        elm.Line().down().at(a.center).length(0.75)
        elm.Resistor().down().label('$12\\,\\Omega$', loc='bot')
        elm.Line().down().toy(piso)
        elm.Line().up().at((b.center[0], piso)).length(0.75)
        elm.SourceI().up().label('3 A', loc='bot')
        elm.Line().up().toy(b.center)
        tierra(4.5, piso, x_rotulo=5.1)
    guardar(d, destinos, 'esquema-escalera')


def barra_de_carga(destinos: list[pathlib.Path]) -> None:
    """Sección 4.6: generadores A (250 V, 0.5 Ω) y B (240 V, 1 Ω) que alimentan la barra 3 por dos líneas."""
    piso = -4.5
    with dibujo() as d:
        elm.Line().up().at((0, piso)).length(0.75)
        fuente_a = elm.SourceV().up().label('250 V', loc='bot')
        elm.Line().up().toy(0)
        b3: elm.Element | None = None
        # De izquierda a derecha: resistencia interna de A, línea 1-3, línea 2-3 y resistencia interna de B; el
        # papel de cada resistor va arriba de su valor, para no chocar con los números de barra.
        for valor, papel, barra in (
            ('$0.5\\,\\Omega$', 'interna', '1'),
            ('$0.5\\,\\Omega$', 'línea 1-3', '3'),
            ('$1\\,\\Omega$', 'línea 2-3', '2'),
            ('$1\\,\\Omega$', 'interna', None),
        ):
            resistor = elm.Resistor().right().label(valor)
            elm.Label().at((resistor.center[0], 1.45)).label(papel, **SECUNDARIO)
            if barra:
                punto = elm.Dot(color=AZUL).label(barra, **NODO)
                if barra == '3':
                    b3 = punto
        elm.Line().down().length(0.75)
        fuente_b = elm.SourceV().down().reverse().label('240 V', loc='top')
        elm.Line().down().toy(piso)
        elm.Line().left().tox(0)
        if b3 is None:
            raise RuntimeError('la lista de resistores no tiene la barra 3, de la que cuelga la carga')

        elm.Line().down().at(b3.center).length(0.75)
        carga = elm.Resistor().down().label('$R_L = 10\\,\\Omega$', loc='bot')
        elm.Label().at((carga.center[0] - 0.95, carga.center[1])).label('carga', **SECUNDARIO)
        elm.Line().down().toy(piso)
        for fuente, nombre, dx in ((fuente_a, 'generador A', -1.9), (fuente_b, 'generador B', 1.9)):
            elm.Label().at((fuente.center[0] + dx, fuente.center[1] - 1.0)).label(nombre, **SECUNDARIO)
        tierra(b3.center[0] + 2, piso, x_rotulo=b3.center[0] + 2.6)
    guardar(d, destinos, 'esquema-barra-de-carga')


def puente(destinos: list[pathlib.Path]) -> None:
    """Sección 4.10.2: puente de 10 V con R1 = R3 = 1 kΩ, R2 = 2 kΩ, Rx = 2.1 kΩ y galvanómetro de 50 Ω."""
    xi, xd, abajo = 4.5, 10.5, -7
    with dibujo() as d:
        elm.Line().up().at((0, abajo)).length(2)
        elm.SourceV().up().label('$v = 10$ V', loc='top')
        elm.Line().up().toy(0)
        elm.Line().right().tox(xd)
        elm.Line().right().at((0, abajo)).tox(xd)

        # Rama izquierda: los nombres a la izquierda y v1 (la tensión de R2) hacia adentro del puente.
        elm.Resistor().down().at((xi, 0)).label('$R_1 = 1$ kΩ')
        p = elm.Dot(color=AZUL).label('$P$', loc='left', color=AZUL, fontsize=24, ofst=(-0.1, 0.35))
        elm.Resistor().down().label('$R_2 = 2$ kΩ').label(('+', '$v_1$', '−'), loc='bot', color=AZUL)
        elm.Line().down().toy(abajo)

        # Rama derecha: los nombres a la derecha y v2 (la tensión de Rx) hacia adentro.
        elm.Resistor().down().at((xd, 0)).label('$R_3 = 1$ kΩ', loc='bot')
        q = elm.Dot(color=AZUL).label('$Q$', loc='right', color=AZUL, fontsize=24, ofst=(0.1, 0.35))
        elm.Resistor().down().label('$R_x = 2.1$ kΩ', loc='bot').label(('+', '$v_2$', '−'), color=AZUL)
        elm.Line().down().toy(abajo)

        # El galvanómetro, modelado por su resistencia, une los puntos medios; I va de P hacia Q.
        elm.Line().right().at(p.center).length(1.5)
        elm.Resistor().right().label('$R_m = 50\\,\\Omega$').label('galvanómetro', loc='bot', **SECUNDARIO)
        elm.Line().right().tox(q.center)
        corriente(d, (p.center[0] + 0.25, p.center[1]), 'right', '$I$')
    guardar(d, destinos, 'esquema-puente-sensibilidad')


def amplificador_altavoz(destinos: list[pathlib.Path]) -> None:
    """Problema de práctica 4.16: el amplificador como vs en serie con Rs, y un altavoz RL en sus terminales."""
    abajo, xt = -4.5, 6.0
    with dibujo() as d:
        elm.Line().up().at((0, abajo)).length(0.75)
        elm.SourceV().up().label('$v_s$', loc='bot')
        elm.Line().up().toy(0)
        elm.Resistor().right().label('$R_s$')
        elm.Line().right().tox(xt)
        elm.Dot(open=True)
        elm.Line().right().length(2)
        elm.Line().down().length(0.75)
        elm.Resistor().down().label('$R_L$', loc='bot').label(('+', '$v_L$', '−'), color=AZUL)
        elm.Line().down().toy(abajo)
        elm.Line().left().tox(xt)
        elm.Dot(open=True)
        elm.Line().left().tox(0)

        # El recuadro de trazos encierra el modelo del amplificador; el altavoz queda afuera.
        for desde, hasta in (((-1.6, 1.3), (xt, 1.3)), ((xt, 1.3), (xt, abajo - 0.6))):
            elm.Line().at(desde).to(hasta).linestyle('--').color(TEXTO_2)
        for desde, hasta in (((xt, abajo - 0.6), (-1.6, abajo - 0.6)), ((-1.6, abajo - 0.6), (-1.6, 1.3))):
            elm.Line().at(desde).to(hasta).linestyle('--').color(TEXTO_2)
        elm.Label().at(((xt - 1.6) / 2, 1.85)).label('amplificador', **SECUNDARIO)
        elm.Label().at((xt + 2, 1.75)).label('altavoz', **SECUNDARIO)
        elm.Label().at((xt + 2, 1.05)).label('20 Ω o 10 Ω', **SECUNDARIO)
    guardar(d, destinos, 'esquema-amplificador-altavoz')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    dos_generadores(destinos)
    escalera(destinos)
    barra_de_carga(destinos)
    puente(destinos)
    amplificador_altavoz(destinos)


if __name__ == '__main__':
    main()
