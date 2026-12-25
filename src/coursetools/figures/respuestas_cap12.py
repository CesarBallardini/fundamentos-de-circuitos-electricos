"""Esquemas propios de las respuestas del capítulo 12: los problemas que dan su circuito trifásico sin figura.

Las tres fases se dibujan en filas (a arriba, b en el medio, c abajo): la fuente a la izquierda, las líneas y la
carga a la derecha. Una impedancia dada en forma polar, o sólo por su potencia, va como un rectángulo con su rótulo;
una dada como R + jX, como resistor y bobina (o capacitor) en serie.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap12 docs/respuestas/img/cap12
"""

import pathlib
import sys
from typing import TYPE_CHECKING, Any

from schemdraw.segments import SegmentArc, SegmentText

from coursetools.figures.esquemas import corriente, dibujo, elm, guardar, nodo, secundario

if TYPE_CHECKING:  # sólo para las anotaciones, que en Python 3.14 se evalúan recién al pedirlas
    from collections.abc import Sequence

    import schemdraw

NOTA_PT = 20  # las notas grises de estos esquemas anchos, mayores que los 16 pt comunes
FILAS: dict[str, float] = {'a': 12, 'b': 6, 'c': 0}
X_FUENTE = 5.0  # abscisa de los bornes a, b, c de la fuente

# Una impedancia: los elementos en serie que la dibujan, cada uno con su rótulo.
type Impedancia = list[tuple[type[elm.Element], str]]


class Wattimetro(elm.Source):
    """Wattímetro: el círculo de los instrumentos de schemdraw con la letra W (el mismo de los apuntes)."""

    def __init__(self, **kwargs: Any) -> None:
        """El círculo de la fuente de schemdraw, sin signos, con la W en el centro."""
        super().__init__(**kwargs)
        self.segments.append(SegmentText((0.5, 0), 'W', fontsize=NOTA_PT))


class Puente(elm.Element):
    """Un conductor que salta con un semicírculo, de 0.8 de largo, otro que lo cruza sin unirse a él."""

    def __init__(self, **kwargs: Any) -> None:
        """Un semicírculo de radio 0.4 entre (0, 0) y (0, 0.8), a lo largo del elemento."""
        super().__init__(**kwargs)
        self.segments.append(SegmentArc((0.4, 0), 0.8, 0.8, theta1=0, theta2=180))
        self.anchors['start'] = (0, 0)
        self.anchors['end'] = (0.8, 0)
        self.params['drop'] = (0.8, 0)


def caja(rotulo: str) -> Impedancia:
    """Una impedancia dibujada como rectángulo con su rótulo (forma polar o símbolo)."""
    return [(elm.ResistorIEC, rotulo)]


def serie(resistencia: str, reactancia: str, reactivo: type[elm.Element] = elm.Inductor) -> Impedancia:
    """Una impedancia R + jX como resistor y bobina (o capacitor) en serie."""
    return [(elm.Resistor, resistencia), (reactivo, reactancia)]


def rama(desde: tuple[float, float], sentido: str, elementos: Impedancia, loc: str = 'top', largo: float = 6) -> None:
    """Los elementos de una impedancia en serie, centrados en un tramo de largo dado que arranca en desde."""
    tramo = (largo - 2 * len(elementos)) / 2
    getattr(elm.Line(), sentido)().at(desde).length(tramo)
    for clase, rotulo in elementos:
        getattr(clase(), sentido)().length(2).label(rotulo, loc=loc)
    getattr(elm.Line(), sentido)().length(tramo)


def fuente_estrella(rotulos: Sequence[str]) -> None:
    """Tres fuentes horizontales con el − en el neutro común n (x = 0) y el + en a, b, c (x = X_FUENTE)."""
    elm.Line().down().at((0, FILAS['a'])).toy(FILAS['c'])
    for fase, rotulo in zip('abc', rotulos, strict=True):
        elm.Line().right().at((0, FILAS[fase])).length(2)
        elm.SourceV().right().label(rotulo, loc='bot', ofst=0.25)
        nodo((X_FUENTE, FILAS[fase]), fase)
    nodo((0, FILAS['b']), 'n', loc='left', ofst=(-0.15, 0))


def fuente_delta(rotulos: Sequence[str]) -> None:
    """Tres fuentes en delta en escalera: Vab entre a y b, Vbc entre b y c, Vca por la izquierda (+ en el primero).

    Los bornes a, b, c quedan en x = X_FUENTE; rotulos son los de Vab, Vbc y Vca.
    """
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    for abajo, rotulo in ((y_b, rotulos[0]), (y_c, rotulos[1])):
        elm.Line().up().at((X_FUENTE, abajo)).length(1.5)
        elm.SourceV().up().label(rotulo, loc='bot', ofst=0.3)
        elm.Line().up().length(1.5)
    elm.Line().left().at((X_FUENTE, y_a)).tox(0)
    elm.Line().down().length(1.5)
    elm.SourceV().down().label(rotulos[2], loc='top', ofst=0.3)
    elm.Line().down().toy(y_c)
    elm.Line().right().tox(X_FUENTE)
    for fase in 'abc':
        nodo((X_FUENTE, FILAS[fase]), fase, loc='top', ofst=(-0.35, 0.05))


def lineas(d: schemdraw.Drawing, x_1: float, impedancia: Impedancia | None = None) -> None:
    """Las líneas de a, b, c a la carga en x_1, con su impedancia si la hay, y las flechas de Ia, Ib, Ic.

    Con impedancia de línea, ésta ocupa de X_FUENTE + 1 a X_FUENTE + 7 y las flechas van después.
    """
    for fase in 'abc':
        y = FILAS[fase]
        if impedancia:
            elm.Line().right().at((X_FUENTE, y)).length(1)
            rama((X_FUENTE + 1, y), 'right', impedancia)
            elm.Line().right().tox(x_1)
            corriente(d, (X_FUENTE + 7.4, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        else:
            elm.Line().right().at((X_FUENTE, y)).tox(x_1)
            corriente(d, (X_FUENTE + 1.2, y), 'right', f'$\\mathbf{{I}}_{fase}$')


def carga_estrella(x_1: float, impedancia: Impedancia) -> float:
    """Una estrella balanceada: de A, B, C (en x_1) al neutro N de la carga, a la derecha. Devuelve la abscisa de N."""
    x_n = x_1 + 6
    for fase in 'abc':
        y = FILAS[fase]
        nodo((x_1, y), fase.upper())
        rama((x_1, y), 'right', impedancia)
    elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
    nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
    return x_n


def carga_delta(x_1: float, impedancia: Impedancia, puente: bool = False) -> float:
    """Una delta balanceada en escalera: AB y BC en la vertical x_1, CA en la vertical x_1 + 5. Devuelve x_1 + 5.

    Con puente, la línea b sigue a la derecha de B y la rama CA la salta sin unirse a ella (para otra carga en
    paralelo); sin puente, la línea b termina en B.
    """
    x_2 = x_1 + 5
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    elm.Line().right().at((x_1, y_a)).tox(x_2)
    elm.Line().right().at((x_1, y_c)).tox(x_2)
    for arriba in (y_a, y_b):
        rama((x_1, arriba), 'down', impedancia, loc='bot')
    if puente:
        rama((x_2, y_c), 'up', impedancia, loc='top', largo=y_b - 0.4 - y_c)
        Puente().up().at((x_2, y_b - 0.4))
        elm.Line().up().at((x_2, y_b + 0.4)).toy(y_a)
    else:
        rama((x_2, y_c), 'up', impedancia, loc='top', largo=y_a - y_c)
    nodo((x_1, y_a), 'A')
    nodo((x_1, y_b), 'B', loc='left', ofst=(-0.15, 0.35))
    nodo((x_1, y_c), 'C', loc='bot', ofst=(0, -0.1))
    return x_2


def wattimetro(x: float, fase: str, rotulo: str) -> None:
    """Un wattímetro en serie con la línea de la fase dada, centrado en x; su bobina de tensión va a la línea b.

    La línea se dibuja antes de x − 1.5 y después de x + 1.5 (el círculo ocupa el resto). Los ± marcan la entrada
    de la bobina de corriente y el extremo de la bobina de tensión que va a la misma línea.
    """
    y = FILAS[fase]
    signo = -1 if y > FILAS['b'] else 1
    medidor = Wattimetro().right().at((x - 1.5, y)).label(rotulo, loc='top' if signo < 0 else 'bot', ofst=0.15)
    borde = (medidor.center[0], medidor.center[1] + signo * 0.5)
    elm.Line().at(borde).to((borde[0], FILAS['b']))
    elm.Dot().at((borde[0], FILAS['b']))
    elm.Label().at((medidor.start[0] + 0.3, y - signo * 0.45)).label('±', fontsize=NOTA_PT)
    elm.Label().at((borde[0] + 0.4, borde[1] + signo * 0.4)).label('±', fontsize=NOTA_PT)


def notas(x_fuente: float, fuente: str, x_carga: float, carga: str, abajo: Sequence[str] = ()) -> None:
    """Las notas grises sobre la fuente y sobre la carga, y las líneas de datos debajo del dibujo."""
    secundario(x_fuente, FILAS['a'] + 1.6, fuente, fontsize=NOTA_PT)
    secundario(x_carga, FILAS['a'] + 1.6, carga, fontsize=NOTA_PT)
    for k, texto in enumerate(abajo):
        secundario(x_carga, FILAS['c'] - 1.8 - 0.9 * k, texto, fontsize=NOTA_PT)


FASES_GENERICAS = ('$\\mathbf{V}_{an}$', '$\\mathbf{V}_{bn}$', '$\\mathbf{V}_{cn}$')


def terna_de_fase(modulo: str, angulo_a: float) -> tuple[str, str, str]:
    """Los rótulos de una terna abc de tensiones de fase: «100∠20° V», «100∠−100° V», «100∠140° V»."""
    a, b, c = (f'${modulo}\\angle{{{((angulo_a + giro + 180) % 360) - 180:g}^\\circ}}$ V' for giro in (0, -120, 120))
    return a, b, c


def problema_12_4(destinos: list[pathlib.Path]) -> None:
    """Fuente balanceada abc de 200 V de línea y estrella de 40∠30° Ω por fase, sin impedancia de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$40\\angle 30^\\circ$ Ω'))
        notas(2.5, 'fuente balanceada, abc', (x_1 + x_n) / 2, 'carga en estrella', ['$V_L = 200$ V'])
    guardar(d, destinos, 'esquema-problema-12-4')


def problema_12_8(destinos: list[pathlib.Path]) -> None:
    """Estrella-estrella abc con Van = 100∠20° V rms, líneas de 0.6 + j1.2 Ω y carga de 10 + j14 Ω por fase."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('100', 20))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('0.6 Ω', '$j1.2$ Ω'))
        x_n = carga_estrella(x_1, serie('10 Ω', '$j14$ Ω'))
        notas(2.5, 'fuente en estrella, abc', (x_1 + x_n) / 2, 'carga en estrella', ['valores rms'])
    guardar(d, destinos, 'esquema-problema-12-8')


def problema_12_9(destinos: list[pathlib.Path]) -> None:
    """Estrella-estrella de cuatro hilos de 120 V, líneas de 1 + j2 Ω, carga de 19 + j13 Ω y neutro sin impedancia."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('120', 0))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('1 Ω', '$j2$ Ω'))
        x_n = carga_estrella(x_1, serie('19 Ω', '$j13$ Ω'))
        y_0 = FILAS['c'] - 2.5
        elm.Line().down().at((x_n, FILAS['c'])).toy(y_0)
        elm.Line().left().tox(0)
        elm.Line().up().toy(FILAS['c'])
        corriente(d, (x_n / 2 + 0.4, y_0), 'left', '$\\mathbf{I}_n$', loc='bot')
        notas(2.5, 'fuente en estrella, abc', (x_1 + x_n) / 2, 'carga en estrella')
        secundario(x_n / 2 - 3, y_0 - 0.8, 'neutro', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-9')


def problema_12_23(destinos: list[pathlib.Path]) -> None:
    """Delta de 25∠60° Ω a 202 V rms de línea, con W1 en la línea A y W2 en la C (bobinas de tensión a la B)."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_w = X_FUENTE + 4
        x_1 = x_w + 6
        for fase in 'abc':
            y = FILAS[fase]
            if fase == 'b':
                elm.Line().right().at((X_FUENTE, y)).tox(x_1)
            else:
                elm.Line().right().at((X_FUENTE, y)).tox(x_w - 1.5)
                elm.Line().right().at((x_w + 1.5, y)).tox(x_1)
            corriente(d, (x_w + 2.2, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        wattimetro(x_w, 'a', '$W_1$')
        wattimetro(x_w, 'c', '$W_2$')
        x_2 = carga_delta(x_1, caja('$25\\angle 60^\\circ$ Ω'))
        notas(2.5, 'fuente balanceada, abc', (x_1 + x_2) / 2, 'carga en delta', ['$V_L = 202$ V rms'])
    guardar(d, destinos, 'esquema-problema-12-23')


def problema_12_24(destinos: list[pathlib.Path]) -> None:
    """Fuente en delta con Vab = 416∠30° V (abc), líneas de 1 + j1 Ω y delta de 60∠30° Ω por fase."""
    with dibujo() as d:
        fuente_delta(('$416\\angle 30^\\circ$ V', '$416\\angle{-90^\\circ}$ V', '$416\\angle 150^\\circ$ V'))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('1 Ω', '$j1$ Ω'))
        x_2 = carga_delta(x_1, caja('$60\\angle 30^\\circ$ Ω'))
        notas(2.5, 'fuente en delta, abc', (x_1 + x_2) / 2, 'carga en delta')
    guardar(d, destinos, 'esquema-problema-12-24')


def problema_12_27(destinos: list[pathlib.Path]) -> None:
    """Fuente en delta con Vab = 208∠0° V rms (abc), líneas de 2 + j1 Ω y estrella de 6 + j4 Ω por fase."""
    with dibujo() as d:
        fuente_delta(('$208\\angle 0^\\circ$ V', '$208\\angle{-120^\\circ}$ V', '$208\\angle 120^\\circ$ V'))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('2 Ω', '$j1$ Ω'))
        x_n = carga_estrella(x_1, serie('6 Ω', '$j4$ Ω'))
        notas(2.5, 'fuente en delta, abc', (x_1 + x_n) / 2, 'carga en estrella', ['valores rms'])
    guardar(d, destinos, 'esquema-problema-12-27')


def problema_12_28(destinos: list[pathlib.Path]) -> None:
    """Estrella de 25∠30° Ω por fase con tensiones de línea de 440 V a 60 Hz, en secuencia abc."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$25\\angle 30^\\circ$ Ω'))
        notas(2.5, 'fuente balanceada, abc', (x_1 + x_n) / 2, 'carga en estrella', ['$V_L = 440$ V, 60 Hz'])
    guardar(d, destinos, 'esquema-problema-12-28')


def problema_12_29(destinos: list[pathlib.Path]) -> None:
    """Estrella-delta con Van = 120∠0° V rms (abc), líneas de 0.4 + j1.2 Ω y delta de 51 + j45 Ω por fase."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('120', 0))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('0.4 Ω', '$j1.2$ Ω'))
        x_2 = carga_delta(x_1, serie('51 Ω', '$j45$ Ω'))
        notas(2.5, 'fuente en estrella, abc', (x_1 + x_2) / 2, 'carga en delta', ['valores rms'])
    guardar(d, destinos, 'esquema-problema-12-29')


def problema_12_31(destinos: list[pathlib.Path]) -> None:
    """Delta balanceada a 240 V de línea y 60 Hz; cada rama toma 6 kW con fp 0.8 en atraso."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_2 = carga_delta(x_1, caja('$\\mathbf{Z}_p$'))
        notas(
            2.5,
            'fuente balanceada, abc',
            (x_1 + x_2) / 2,
            'carga en delta',
            ['$V_L = 240$ V, 60 Hz', 'cada rama: 6 kW, fp 0.8 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-31')


def problema_12_32(destinos: list[pathlib.Path]) -> None:
    """Estrella balanceada con Vab = 240∠0° V a 60 Hz; cada fase toma 5 kW con fp 0.5 en atraso."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_Y$'))
        notas(
            2.5,
            'fuente balanceada, abc',
            (x_1 + x_n) / 2,
            'carga en estrella',
            ['$\\mathbf{V}_{ab} = 240\\angle 0^\\circ$ V, 60 Hz', 'cada fase: 5 kW, fp 0.5 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-32')


def problema_12_33(destinos: list[pathlib.Path]) -> None:
    """Estrella que toma 4800 VA con fp 0.9 en atraso a 208 V de fase."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_Y$'))
        notas(
            2.5,
            'fuente balanceada',
            (x_1 + x_n) / 2,
            'carga en estrella',
            ['$V_p = 208$ V', 'en total: 4800 VA, fp 0.9 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-33')


def problema_12_34(destinos: list[pathlib.Path]) -> None:
    """Estrella de 10 − j16 Ω por fase alimentada con 220 V de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, serie('10 Ω', '$-j16$ Ω', elm.Capacitor))
        notas(2.5, 'generador balanceado, abc', (x_1 + x_n) / 2, 'carga en estrella', ['$V_L = 220$ V'])
    guardar(d, destinos, 'esquema-problema-12-34')


def problema_12_35(destinos: list[pathlib.Path]) -> None:
    """Delta de 60 + j30 Ω y estrella de 40 + j10 Ω por fase sobre las mismas líneas, a 230 V rms de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        x_2 = x_1 + 5
        x_3 = x_2 + 3
        for fase in 'abc':
            y = FILAS[fase]
            elm.Line().right().at((X_FUENTE, y)).tox(x_1)
            corriente(d, (X_FUENTE + 1.2, y), 'right', f'$\\mathbf{{I}}_{fase}$')
            if fase == 'b':
                elm.Line().right().at((x_1, y)).tox(x_3)
            else:
                elm.Line().right().at((x_2, y)).tox(x_3)
                elm.Dot().at((x_2, y))
        carga_delta(x_1, serie('60 Ω', '$j30$ Ω'), puente=True)
        x_n = x_3 + 6
        for fase in 'abc':
            rama((x_3, FILAS[fase]), 'right', serie('40 Ω', '$j10$ Ω'))
        elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
        nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada, abc', fontsize=NOTA_PT)
        secundario((x_1 + x_2) / 2, FILAS['a'] + 1.6, 'delta', fontsize=NOTA_PT)
        secundario((x_3 + x_n) / 2, FILAS['a'] + 1.6, 'estrella', fontsize=NOTA_PT)
        secundario((x_1 + x_n) / 2, FILAS['c'] - 1.8, '$V_L = 230$ V rms', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-35')


def problema_12_36(destinos: list[pathlib.Path]) -> None:
    """Línea de 4 + j1 Ω por fase que alimenta una carga de 1 MVA con fp 0.75 en atraso a 4200 V de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('4 Ω', '$j1$ Ω'))
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_Y$'))
        notas(
            2.5,
            'fuente balanceada, abc',
            (x_1 + x_n) / 2,
            'carga (estrella equivalente)',
            ['$V_L = 4200$ V en la carga', '1 MVA, fp 0.75 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-36')


def problema_12_37(destinos: list[pathlib.Path]) -> None:
    """Estrella balanceada que toma 12 kW con fp 0.6 en adelanto a 208 V de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_L$'))
        notas(
            2.5,
            'fuente balanceada',
            (x_1 + x_n) / 2,
            'carga en estrella',
            ['$V_L = 208$ V', 'en total: 12 kW, fp 0.6 en adelanto'],
        )
    guardar(d, destinos, 'esquema-problema-12-37')


def problema_12_41(destinos: list[pathlib.Path]) -> None:
    """Delta balanceada que toma 5 kW con fp 0.8 en atraso a 400 V eficaces de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_2 = carga_delta(x_1, caja('$\\mathbf{Z}_\\Delta$'))
        notas(
            2.5,
            'fuente balanceada',
            (x_1 + x_2) / 2,
            'carga en delta',
            ['$V_L = 400$ V rms', 'en total: 5 kW, fp 0.8 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-41')


def problema_12_42(destinos: list[pathlib.Path]) -> None:
    """Estrella de 30 − j40 Ω por fase que absorbe 7.2 kW de un generador balanceado."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, serie('30 Ω', '$-j40$ Ω', elm.Capacitor))
        notas(2.5, 'generador balanceado', (x_1 + x_n) / 2, 'carga en estrella', ['en total: 7.2 kW'])
    guardar(d, destinos, 'esquema-problema-12-42')


# Los esquemas de 12.44–12.85 (segunda mitad de los problemas).

FASES = 'abc'


def carga_estrella_fases(x_1: float, impedancias: Sequence[Impedancia]) -> float:
    """Una estrella con una impedancia por fase (a, b, c en ese orden) de A, B, C al neutro N. Devuelve su abscisa."""
    x_n = x_1 + 6
    for fase, impedancia in zip(FASES, impedancias, strict=True):
        y = FILAS[fase]
        nodo((x_1, y), fase.upper())
        rama((x_1, y), 'right', impedancia)
    elm.Line().down().at((x_n, FILAS['a'])).toy(FILAS['c'])
    nodo((x_n, FILAS['b']), 'N', loc='right', ofst=(0.15, 0))
    return x_n


def carga_delta_ramas(x_1: float, ramas: Sequence[Impedancia]) -> float:
    """Una delta en escalera con una impedancia por rama (AB, BC, CA, en ese orden), como carga_delta.

    Devuelve x_1 + 5.
    """
    x_2 = x_1 + 5
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    elm.Line().right().at((x_1, y_a)).tox(x_2)
    elm.Line().right().at((x_1, y_c)).tox(x_2)
    rama((x_1, y_a), 'down', ramas[0], loc='bot')
    rama((x_1, y_b), 'down', ramas[1], loc='bot')
    rama((x_2, y_c), 'up', ramas[2], loc='top', largo=y_a - y_c)
    nodo((x_1, y_a), 'A')
    nodo((x_1, y_b), 'B', loc='left', ofst=(-0.15, 0.35))
    nodo((x_1, y_c), 'C', loc='bot', ofst=(0, -0.1))
    return x_2


def neutro(d: schemdraw.Drawing, x_n: float, flecha: bool = True) -> float:
    """El neutro de N (en x_n) a n por debajo de la fila c, con la flecha de In de N hacia n. Devuelve su ordenada."""
    y_0 = FILAS['c'] - 2.5
    elm.Line().down().at((x_n, FILAS['c'])).toy(y_0)
    elm.Line().left().tox(0)
    elm.Line().up().toy(FILAS['c'])
    if flecha:
        corriente(d, (x_n / 2 + 0.4, y_0), 'left', '$\\mathbf{I}_n$', loc='bot')
    secundario(x_n / 2 - 3, y_0 - 0.8, 'neutro', fontsize=NOTA_PT)
    return y_0


def cargas_en_derivacion(x_0: float, cargas: Sequence[Sequence[str]], ancho: float = 6, paso: float = 7.5) -> float:
    """Cargas trifásicas dadas por sus datos, cada una un rectángulo bajo las líneas, en paralelo.

    Las líneas a, b, c siguen a la derecha de x_0; de cada una baja un conductor al borde superior de cada
    rectángulo, y los que bajan de a y de b saltan con un puente las líneas que cruzan. cargas da las líneas de
    texto de cada rectángulo. Devuelve la abscisa del centro del conjunto.
    """
    y_a, y_b, y_c = FILAS['a'], FILAS['b'], FILAS['c']
    alto = 0.9 * max(len(texto) for texto in cargas) + 0.9
    y_arriba = y_c - 2
    xs = [x_0 + 1 + k * paso for k in range(len(cargas))]
    bajadas = (1.2, ancho / 2, ancho - 1.2)  # de a, b, c, desde el borde izquierdo del rectángulo
    for fase, y, dx in zip(FASES, (y_a, y_b, y_c), bajadas, strict=True):
        elm.Line().right().at((x_0, y)).tox(xs[-1] + dx)
        for k, x in enumerate(xs):
            x_b = x + dx
            if k < len(xs) - 1:
                elm.Dot().at((x_b, y))
            y_actual = y
            for y_cruce in (y_b, y_c):
                if y_cruce < y:
                    elm.Line().down().at((x_b, y_actual)).toy(y_cruce + 0.4)
                    Puente().down().at((x_b, y_cruce + 0.4))
                    y_actual = y_cruce - 0.4
            elm.Line().down().at((x_b, y_actual)).toy(y_arriba)
            secundario(x_b - 0.35, y_arriba + 0.45, fase, fontsize=NOTA_PT)
    for x, texto in zip(xs, cargas, strict=True):
        elm.Rect((x, y_arriba - alto), (x + ancho, y_arriba)).right().at((0, 0))
        for k, renglon in enumerate(texto):
            elm.Label().at((x + ancho / 2, y_arriba - 0.9 * (k + 1))).label(renglon, fontsize=NOTA_PT)
    return (xs[0] + xs[-1] + ancho) / 2


def problema_12_44(destinos: list[pathlib.Path]) -> None:
    """Línea de 1 + j3 Ω por fase que alimenta una delta balanceada de 12 + j5 kVA con 240 V de línea en la carga."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('1 Ω', '$j3$ Ω'))
        x_2 = carga_delta(x_1, caja('$\\mathbf{Z}_\\Delta$'))
        notas(
            2.5,
            'fuente balanceada',
            (x_1 + x_2) / 2,
            'carga en delta',
            ['$V_L = 240$ V en la carga', 'en total: $12 + j5$ kVA'],
        )
    guardar(d, destinos, 'esquema-problema-12-44')


def problema_12_45(destinos: list[pathlib.Path]) -> None:
    """Línea de 0.5 + j2 Ω por fase que alimenta una estrella de 450 kW con fp 0.708 en atraso a 440 V de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('0.5 Ω', '$j2$ Ω'))
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_Y$'))
        notas(
            2.5,
            'generador balanceado',
            (x_1 + x_n) / 2,
            'carga en estrella',
            ['$V_L = 440$ V en la carga', '450 kW, fp 0.708 en atraso'],
        )
    guardar(d, destinos, 'esquema-problema-12-45')


def problema_12_46(destinos: list[pathlib.Path]) -> None:
    """Tres resistencias de 100 Ω a 110 V de línea: en estrella (a) y en delta (b), sin impedancia de línea."""
    resistor: Impedancia = [(elm.Resistor, '100 Ω')]
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, resistor)
        notas(2.5, 'fuente balanceada', (x_1 + x_n) / 2, 'en estrella', ['$V_L = 110$ V'])
    guardar(d, destinos, 'esquema-problema-12-46a')
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_2 = carga_delta(x_1, resistor)
        notas(2.5, 'fuente balanceada', (x_1 + x_2) / 2, 'en delta', ['$V_L = 110$ V'])
    guardar(d, destinos, 'esquema-problema-12-46b')


def problema_12_47(destinos: list[pathlib.Path]) -> None:
    """Tres cargas balanceadas en paralelo (250 kVA, 300 kVA y 450 kVA) a 13.8 kV de línea, sin impedancia de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('carga 1', '250 kVA', 'fp 0.8', 'en atraso'),
                ('carga 2', '300 kVA', 'fp 0.95', 'en adelanto'),
                ('carga 3', '450 kVA', 'fp 1'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, '$V_L = 13.8$ kV', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-47')


def problema_12_48(destinos: list[pathlib.Path]) -> None:
    """Estrella de 240 V rms (abc), líneas de 2 + j3 Ω y delta desbalanceada de 40 + j15, 60 y 18 − j12 Ω."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('240', 0))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('2 Ω', '$j3$ Ω'))
        x_2 = carga_delta_ramas(
            x_1,
            [serie('40 Ω', '$j15$ Ω'), [(elm.Resistor, '60 Ω')], serie('18 Ω', '$-j12$ Ω', elm.Capacitor)],
        )
        notas(2.5, 'fuente en estrella, abc', (x_1 + x_2) / 2, 'carga en delta', ['valores rms'])
    guardar(d, destinos, 'esquema-problema-12-48')


def problema_12_49(destinos: list[pathlib.Path]) -> None:
    """Tres ramas de 20 + j10 Ω a 220 V rms de línea: en delta (a) y en estrella (b)."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_2 = carga_delta(x_1, serie('20 Ω', '$j10$ Ω'))
        notas(2.5, 'fuente balanceada', (x_1 + x_2) / 2, 'en delta', ['$V_L = 220$ V rms'])
    guardar(d, destinos, 'esquema-problema-12-49a')
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, serie('20 Ω', '$j10$ Ω'))
        notas(2.5, 'fuente balanceada', (x_1 + x_n) / 2, 'en estrella', ['$V_L = 220$ V rms'])
    guardar(d, destinos, 'esquema-problema-12-49b')


def problema_12_50(destinos: list[pathlib.Path]) -> None:
    """Dos estrellas en paralelo a 240 V rms de línea: una de 3 kW con fp 1 y otra de impedancia Z2 por fase."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_c = cargas_en_derivacion(
            x_1, [('carga 1', 'en estrella', '3 kW, fp 1'), ('carga 2', 'en estrella', '$\\mathbf{Z}_2$ por fase')]
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 2.5, '$V_L = 240$ V rms', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, 'en total: 8 kVA, fp 0.6 en atraso', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-50')


def problema_12_52(destinos: list[pathlib.Path]) -> None:
    """Estrella-estrella de cuatro hilos: Van = 120∠120°, Vbn = 120∠0°, Vcn = 120∠−120° V; 20∠60°, 30∠0°, 40∠30° Ω."""
    with dibujo() as d:
        fuente_estrella(
            ('$120\\angle 120^\\circ$ V', '$120\\angle 0^\\circ$ V', '$120\\angle{-120^\\circ}$ V'),
        )
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella_fases(
            x_1,
            [caja('$20\\angle 60^\\circ$ Ω'), caja('$30\\angle 0^\\circ$ Ω'), caja('$40\\angle 30^\\circ$ Ω')],
        )
        neutro(d, x_n)
        notas(2.5, 'fuente en estrella', (x_1 + x_n) / 2, 'carga en estrella')
    guardar(d, destinos, 'esquema-problema-12-52')


def problema_12_54(destinos: list[pathlib.Path]) -> None:
    """Estrella de 210 V rms (abc) con neutros unidos y cargas de 80, 60 + j90 y j80 Ω."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('210', 0))
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella_fases(
            x_1, [[(elm.Resistor, '80 Ω')], serie('60 Ω', '$j90$ Ω'), [(elm.Inductor, '$j80$ Ω')]]
        )
        y_0 = neutro(d, x_n, flecha=False)
        notas(2.5, 'fuente en estrella, abc', (x_1 + x_n) / 2, 'carga en estrella')
        secundario((x_1 + x_n) / 2, y_0 - 0.8, 'valores rms', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-54')


def problema_12_68(destinos: list[pathlib.Path]) -> None:
    """Alternador en estrella que alimenta un motor: 330 V de línea, 8.4 A de línea y 4.5 kW en total."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_c = cargas_en_derivacion(x_1, [('motor',)])
        secundario(2.5, FILAS['a'] + 1.6, 'alternador en estrella', fontsize=NOTA_PT)
        secundario(x_c + 1, FILAS['a'] + 2.5, '$V_L = 330$ V, $I_L = 8.4$ A', fontsize=NOTA_PT)
        secundario(x_c + 1, FILAS['a'] + 1.6, 'en total: 4.5 kW', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-68')


def problema_12_69(destinos: list[pathlib.Path]) -> None:
    """Línea de 0.4 − j0.8 Ω que alimenta tres cargas balanceadas (16 kVA, 12 kVA, 8 kW) a 208 V rms en la carga."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, caja('$0.4 - j0.8$ Ω'))
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('carga 1', '16 kVA', 'fp 0.85', 'en atraso'),
                ('carga 2', '12 kVA', 'fp 0.6', 'en atraso'),
                ('carga 3', '8 kW', 'fp 1'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, '$V_L = 208$ V rms en las cargas, 60 Hz', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-69')


def problema_12_70(destinos: list[pathlib.Path]) -> None:
    """Motor en estrella a 240 V de línea y 6 A, con W1 en la línea a y W2 en la c (bobinas de tensión a la b)."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_w = X_FUENTE + 4
        x_1 = x_w + 6
        for fase in FASES:
            y = FILAS[fase]
            if fase == 'b':
                elm.Line().right().at((X_FUENTE, y)).tox(x_1)
            else:
                elm.Line().right().at((X_FUENTE, y)).tox(x_w - 1.5)
                elm.Line().right().at((x_w + 1.5, y)).tox(x_1)
            corriente(d, (x_w + 2.2, y), 'right', f'$\\mathbf{{I}}_{fase}$')
        wattimetro(x_w, 'a', '$W_1$')
        wattimetro(x_w, 'c', '$W_2$')
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_p$'))
        notas(
            2.5,
            'fuente balanceada',
            (x_1 + x_n) / 2,
            'motor en estrella',
            ['$V_L = 240$ V, $I_L = 6$ A', '$P_1 = 1200$ W, $P_2 = -400$ W'],
        )
    guardar(d, destinos, 'esquema-problema-12-70')


def problema_12_77(destinos: list[pathlib.Path]) -> None:
    """Generador de 3.6 kVA con fp 0.85 en atraso; cada línea pierde 80 W y la carga recibe 2500 W."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, caja('$\\mathbf{Z}_l$'))
        cargas_en_derivacion(x_1, [('carga', '2500 W')])
        secundario(4.5, FILAS['a'] + 2.5, 'generador', fontsize=NOTA_PT)
        secundario(4.5, FILAS['a'] + 1.6, '3.6 kVA, fp 0.85 en atraso', fontsize=NOTA_PT)
        secundario(X_FUENTE + 4, FILAS['c'] - 1.8, 'cada línea: 80 W', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-77')


def problema_12_78(destinos: list[pathlib.Path]) -> None:
    """Estrella inductiva de 51 kW y 60 kVA a 440 V y 60 Hz, con un capacitor C en paralelo con cada fase."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, caja('$\\mathbf{Z}_Y$'))
        for fase in FASES:
            y = FILAS[fase]
            for x in (x_1 + 0.6, x_n - 0.6):
                elm.Dot().at((x, y))
            elm.Line().down().at((x_1 + 0.6, y)).length(1.8)
            elm.Line().right().length(1.4)
            elm.Capacitor().right().length(2).label('$C$', loc='bot')
            elm.Line().right().tox(x_n - 0.6)
            elm.Line().up().toy(y)
        notas(2.5, 'fuente balanceada', (x_1 + x_n) / 2, 'carga inductiva en estrella')
        for k, texto in enumerate(('$V_L = 440$ V, 60 Hz', '51 kW, 60 kVA', 'fp corregido: 0.95 en atraso')):
            secundario((x_1 + x_n) / 2, FILAS['c'] - 3.2 - 0.9 * k, texto, fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-78')


def problema_12_79(destinos: list[pathlib.Path]) -> None:
    """Generador abc con Van = 255∠0° V, líneas de 2 Ω y motor en estrella de 12 + j5 Ω por fase."""
    with dibujo() as d:
        fuente_estrella(terna_de_fase('255', 0))
        x_1 = X_FUENTE + 10
        lineas(d, x_1, [(elm.Resistor, '2 Ω')])
        x_n = carga_estrella(x_1, serie('12 Ω', '$j5$ Ω'))
        notas(2.5, 'generador, abc', (x_1 + x_n) / 2, 'motor en estrella')
    guardar(d, destinos, 'esquema-problema-12-79')


def problema_12_80(destinos: list[pathlib.Path]) -> None:
    """Tres cargas balanceadas (6 kVA, una desconocida, 8 kW) que toman 84.6 A con fp 0.8 en atraso a 208 V."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('carga 1', '6 kVA', 'fp 0.83', 'en atraso'),
                ('carga 2', 'desconocida'),
                ('carga 3', '8 kW', 'fp 0.7071', 'en adelanto'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 2.5, '$V_L = 208$ V rms en las cargas, $I_L = 84.6$ A rms', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, 'en total: fp 0.8 en atraso', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-80')


def problema_12_81(destinos: list[pathlib.Path]) -> None:
    """Línea de 0.02 + j0.05 Ω que alimenta cuatro cargas balanceadas con 480 V de línea en las cargas."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, caja('$0.02 + j0.05$ Ω'))
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('carga 1', '150 kVA', 'fp 0.8', 'en adelanto'),
                ('carga 2', '100 kW', 'fp 1'),
                ('carga 3', '200 kVA', 'fp 0.6', 'en atraso'),
                ('carga 4', '80 kW', '95 kvar', '(inductiva)'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, '$V_L = 480$ V en las cargas', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-81')


def problema_12_82(destinos: list[pathlib.Path]) -> None:
    """Línea de 2 + j6 Ω con una estrella de 400 kVA (fp 0.8 en atraso) y una delta de 10 + j8 Ω a 2400 V rms."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 10
        lineas(d, x_1, serie('2 Ω', '$j6$ Ω'))
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('carga 1', 'en estrella', '400 kVA', 'fp 0.8', 'en atraso'),
                ('carga 2', 'en delta', '$10 + j8$ Ω', 'por rama'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, '$V_L = 2400$ V rms en las cargas', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-82')


def problema_12_83(destinos: list[pathlib.Path]) -> None:
    """Motor de 120 hp (rendimiento 95 %, fp 0.707 en atraso) en paralelo con un calefactor de 80 kW, a 480 V rms."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_c = cargas_en_derivacion(
            x_1,
            [
                ('motor', '120 hp', 'rendimiento', '95 %', 'fp 0.707', 'en atraso'),
                ('calefactor', '80 kW', 'fp 1'),
            ],
        )
        secundario(2.5, FILAS['a'] + 1.6, 'fuente balanceada', fontsize=NOTA_PT)
        secundario(x_c, FILAS['a'] + 1.6, '$V_L = 480$ V rms', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-12-83')


def problema_12_85(destinos: list[pathlib.Path]) -> None:
    """Calefactor de tres resistencias R iguales en estrella que da 27 kW a 240 V de línea."""
    with dibujo() as d:
        fuente_estrella(FASES_GENERICAS)
        x_1 = X_FUENTE + 5
        lineas(d, x_1)
        x_n = carga_estrella(x_1, [(elm.Resistor, '$R$')])
        notas(
            2.5, 'fuente balanceada', (x_1 + x_n) / 2, 'calefactor en estrella', ['$V_L = 240$ V', 'en total: 27 kW']
        )
    guardar(d, destinos, 'esquema-problema-12-85')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    for n in (4, 8, 9, 23, 24, 27, 28, 29, 31, 32, 33, 34, 35, 36, 37, 41, 42):
        globals()[f'problema_12_{n}'](destinos)
    for n in (44, 45, 46, 47, 48, 49, 50, 52, 54, 68, 69, 70, 77, 78, 79, 80, 81, 82, 83, 85):
        globals()[f'problema_12_{n}'](destinos)


if __name__ == '__main__':
    main()
