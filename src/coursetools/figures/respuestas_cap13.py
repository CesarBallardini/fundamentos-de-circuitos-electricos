"""Esquemas propios de las respuestas del capítulo 13: los problemas que dan su circuito sin figura.

Las bobinas acopladas llevan su punto de polaridad junto a un extremo; los transformadores, el símbolo con núcleo de
schemdraw y un punto chico del lado de afuera de cada devanado, como en los esquemas de los apuntes del capítulo.
Una impedancia dada en forma polar, o sólo por su potencia, va como un rectángulo con su rótulo.

Uso:
uv run --frozen --group graficas python -X utf8 -I -m coursetools.figures.respuestas_cap13 docs/respuestas/img/cap13
"""

import pathlib
import sys

from coursetools.figures.esquemas import corriente, dibujo, elm, guardar, secundario

NOTA_PT = 18  # las notas grises de estos esquemas, un poco mayores que los 16 pt comunes
RADIO_PUNTO = 0.11  # puntos de polaridad, más chicos que los de un nodo
ESCALA_TRAFO = 1.5  # escala del símbolo de transformador (1.6 unidades de alto sin escalar)


def transformador(
    x: float, alto: float, punto_primario: str = 'arriba', punto_secundario: str = 'arriba'
) -> elm.Element:
    """Un transformador con núcleo entre las líneas y = 0 y y = alto, con los bornes del primario en x.

    Los terminales del símbolo se unen con conductores verticales a las dos líneas; los puntos de polaridad van del
    lado de afuera de cada devanado. Devuelve el elemento, con los anclajes p1, p2 (primario) y s1, s2.
    """
    y0 = (alto - 1.6 * ESCALA_TRAFO) / 2
    t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x, y0)).anchor('p2')
    for terminal in (t.p1, t.s1):
        elm.Line().up().at(terminal).toy(alto)
    for terminal in (t.p2, t.s2):
        elm.Line().down().at(terminal).toy(0)
    y_p = t.p1[1] - 0.25 if punto_primario == 'arriba' else t.p2[1] + 0.25
    y_s = t.s1[1] - 0.25 if punto_secundario == 'arriba' else t.s2[1] + 0.25
    elm.Dot(radius=RADIO_PUNTO).at((t.p1[0] - 0.32, y_p))
    elm.Dot(radius=RADIO_PUNTO).at((t.s1[0] + 0.32, y_s))
    return t


def fuente(x: float, alto: float, rotulo: str) -> None:
    """Fuente de tensión senoidal (+ arriba) de (x, 0) a (x, alto), con su rótulo a la izquierda."""
    elm.Line().up().at((x, 0)).length((alto - 3) / 2)
    elm.SourceSin().up().label(rotulo, loc='top', ofst=0.3)
    elm.Line().up().toy(alto)


def carga(x: float, alto: float, clase: type[elm.Element], rotulo: str) -> None:
    """Un elemento vertical de (x, alto) a (x, 0), con su rótulo a la derecha."""
    elm.Line().down().at((x, alto)).length((alto - 3) / 2)
    clase().down().label(rotulo, loc='bot', ofst=0.3)
    elm.Line().down().toy(0)


def problema_13_3(destinos: list[pathlib.Path]) -> None:
    """Las dos bobinas acopladas en serie: a) aditiva (la corriente entra por los dos puntos), b) opuesta."""
    filas = ((5.0, 'a) aditiva', 'izquierda', '250'), (0, 'b) opuesta', 'derecha', '150'))
    with dibujo() as d:
        for y, inciso, segundo_punto, total in filas:
            elm.Dot(open=True).at((0, y))
            elm.Line().right().length(1.2)
            l1 = elm.Inductor().right().label('$L_1$', loc='bot')
            elm.Line().right().length(0.6)
            l2 = elm.Inductor().right().label('$L_2$', loc='bot')
            elm.Line().right().length(1.2)
            elm.Dot(open=True)
            # El rulo de cada bobina ocupa una unidad centrada en el elemento: el punto va sobre un extremo.
            elm.Dot(radius=RADIO_PUNTO).at((l1.center[0] - 0.6, y + 0.45))
            x_punto = l2.center[0] - 0.6 if segundo_punto == 'izquierda' else l2.center[0] + 0.6
            elm.Dot(radius=RADIO_PUNTO).at((x_punto, y + 0.45))
            elm.Arc2(arrow='<->', k=0.3).at((l1.center[0], y + 0.4)).to((l2.center[0], y + 0.4)).label(
                '$M$', loc='top'
            )
            corriente(d, (0.15, y), 'right', '$i$', loc='bot')
            secundario((l1.center[0] + l2.center[0]) / 2, y + 2.5, f'{inciso}: {total} mH', fontsize=NOTA_PT)
        secundario(5.0, -1.6, '$L_1 = 3L_2$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-3')


def problema_13_37(destinos: list[pathlib.Path]) -> None:
    """El transformador elevador ideal de 480/2400 V rms con la carga resistiva que recibe 50 kW."""
    alto = 4.5
    xt = 5.0
    with dibujo() as d:
        fuente(0, alto, '480 V rms')
        elm.Line().right().at((0, alto)).tox(xt)
        corriente(d, (1.4, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('480/2400 V', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 4)
        corriente(d, (t.s1[0] + 0.5, alto), 'right', '$\\mathbf{I}_2$', loc='bot')
        carga(t.s1[0] + 4, alto, elm.Resistor, '$R$')
        elm.Line().left().at((t.s1[0] + 4, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(t.s1[0] + 4, -0.7, 'carga: 50 kW', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-37')


def problema_13_38(destinos: list[pathlib.Path]) -> None:
    """El transformador de 2300/230 V rms con 2∠10° Ω en el primario y la carga de fp 0.6 en adelanto."""
    alto = 4.5
    xt = 6.0
    with dibujo() as d:
        elm.Dot(open=True).at((0, alto))
        elm.Line().right().length(1)
        elm.ResistorIEC().right().label('2∠10° Ω', loc='top')
        elm.Line().right().tox(xt)
        elm.Dot(open=True).at((0, 0))
        elm.Arrow(headwidth=0.3, headlength=0.4).right().at((-0.2, alto / 2)).length(1.6).label(
            '$\\mathbf{Z}_{ent}$', loc='top'
        )
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('2300/230 V', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        carga(t.s1[0] + 3, alto, elm.ResistorIEC, '$\\mathbf{Z}_L$')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(t.s1[0] + 3.6, -0.7, 'fp 0.6 adelantado', fontsize=NOTA_PT)
        secundario(xt + 0.5, -1.6, 'transformador de 4 kVA; carga supuesta de 4 kVA a 230 V', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-38')


def problema_13_39(destinos: list[pathlib.Path]) -> None:
    """El transformador de 1200/240 V rms con 60∠−30° Ω del lado de alta y la carga 0.8∠10° Ω del de baja."""
    alto = 4.5
    xt = 8.0
    with dibujo() as d:
        fuente(0, alto, '1200 V rms')
        elm.Line().right().at((0, alto)).length(1)
        elm.ResistorIEC().right().label('60∠−30° Ω', loc='top')
        elm.Line().right().tox(xt)
        corriente(d, (5.6, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('1200/240 V', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        corriente(d, (t.s1[0] + 0.5, alto), 'right', '$\\mathbf{I}_2$', loc='bot')
        carga(t.s1[0] + 3, alto, elm.ResistorIEC, '0.8∠10° Ω')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-39')


def problema_13_40(destinos: list[pathlib.Path]) -> None:
    """La fuente de Thevenin 10 cos 2000t V con 100 Ω, el transformador ideal 1:5 y la carga de 200 Ω."""
    alto = 4.5
    xt = 7.0
    with dibujo() as d:
        fuente(0, alto, '$10\\cos 2000t$ V')
        elm.Line().right().at((0, alto)).length(1)
        elm.Resistor().right().label('100 Ω', loc='top')
        elm.Line().right().tox(xt)
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('$1 : 5$', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        carga(t.s1[0] + 3, alto, elm.Resistor, '200 Ω')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(2.0, -0.7, 'fuente de Thevenin', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-40')


def autotransformador(x: float, y_abajo: float, vueltas: int, toma: int) -> elm.Element:
    """Un autotransformador con núcleo: el devanado de x, y_abajo hacia arriba, con la toma en tapP<toma>.

    Lleva el punto de polaridad en el extremo superior de cada parte (serie y común), del lado de afuera del
    devanado, como en la figura 13.131 del libro. Devuelve el elemento, con los anclajes p1 (arriba), p2 y la toma.
    """
    t = elm.Transformer(t1=vueltas, t2=0, core=True).scale(ESCALA_TRAFO).at((x, y_abajo)).anchor('p2')
    y_toma = getattr(t, f'tapP{toma}')[1]
    elm.Dot(radius=RADIO_PUNTO).at((x - 0.75, t.p1[1] - 0.25))
    elm.Dot(radius=RADIO_PUNTO).at((x - 0.75, y_toma - 0.25))
    return t


def problema_13_66(destinos: list[pathlib.Path]) -> None:
    """El autotransformador elevador ideal 1:4 con 420 V en la parte común y la carga de 120 Ω en todo el devanado."""
    xt, y0 = 6.0, -1.8
    with dibujo() as d:
        t = autotransformador(xt, 0, 8, 2)
        elm.Line().down().at(t.p2).toy(y0)
        elm.Line().left().tox(0)
        elm.SourceSin().up().label('420 V', loc='top', ofst=0.3)
        elm.Line().right().tox(xt)
        elm.Dot().at(t.tapP2)
        corriente(d, (1.2, t.tapP2[1]), 'right', '$\\mathbf{I}_1$', loc='top')
        elm.Line().up().at(t.p1).length(0.8)
        elm.Line().right().length(4.5)
        corriente(d, (xt + 0.8, t.p1[1] + 0.8), 'right', '$\\mathbf{I}_2$', loc='top')
        elm.Line().down().length(1.6)
        elm.Resistor().down().label('120 Ω', loc='bot', ofst=0.3)
        elm.Line().down().toy(y0)
        elm.Line().left().tox(xt)
        elm.Dot().at((xt, y0))
        secundario(xt - 2.6, (t.p1[1] + t.tapP2[1]) / 2, 'parte serie', fontsize=NOTA_PT)
        secundario(xt - 2.6, t.tapP2[1] / 2 - 0.3, 'parte común', fontsize=NOTA_PT)
        secundario(xt + 0.5, y0 - 0.7, 'autotransformador ideal elevador, $V_1 : V_2 = 1 : 4$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-66')


def problema_13_67(destinos: list[pathlib.Path]) -> None:
    """El autotransformador reductor con toma al 40 %: 400 V en todo el devanado y la carga de 5 kVA en la toma.

    El núcleo queda a la derecha del devanado: la fuente llega por arriba desde la derecha y la carga sale de la
    toma hacia la izquierda, sin cruzarlo.
    """
    xt, y0 = 6.0, -1.2
    x_fuente = xt + 4.5
    with dibujo() as d:
        t = autotransformador(xt, 0, 10, 4)
        y_tope = t.p1[1] + 0.8
        elm.Line().up().at(t.p1).toy(y_tope)
        elm.Line().right().tox(x_fuente)
        corriente(d, (x_fuente - 0.6, y_tope), 'left', '$\\mathbf{I}_1$', loc='top')
        elm.Line().down().length((y_tope - y0 - 3) / 2)
        elm.SourceSin().down().reverse().label('400 V, 60 Hz', loc='bot', ofst=0.3)
        elm.Line().down().toy(y0)
        elm.Line().left().tox(0)
        elm.Line().up().length(0.3)
        elm.ResistorIEC().up().label('5 kVA, fp 1', loc='top', ofst=0.3)
        elm.Line().up().toy(t.tapP4[1])
        elm.Line().right().tox(xt)
        elm.Dot()
        corriente(d, (xt - 1.0, t.tapP4[1]), 'left', '$\\mathbf{I}_2$', loc='top')
        elm.Line().down().at(t.p2).toy(y0)
        elm.Dot()
        secundario(xt - 2.6, (t.p1[1] + t.tapP4[1]) / 2, 'parte serie', fontsize=NOTA_PT)
        secundario(xt - 2.6, t.tapP4[1] / 2 + 0.2, 'parte común', fontsize=NOTA_PT)
        secundario(xt, y0 - 0.7, 'autotransformador ideal reductor; toma al 40 % de las vueltas', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-67')


def unidad(x: float, y0: float) -> elm.Element:
    """Una unidad monofásica de un banco: transformador con núcleo, primario en x, terminal p2 a la altura y0.

    Los dos puntos van en el extremo superior de cada devanado, del lado de afuera.
    """
    t = elm.Transformer(t1=4, t2=4, core=True).scale(ESCALA_TRAFO).at((x, y0)).anchor('p2')
    elm.Dot(radius=RADIO_PUNTO).at((t.p1[0] - 0.32, t.p1[1] - 0.25))
    elm.Dot(radius=RADIO_PUNTO).at((t.s1[0] + 0.32, t.s1[1] - 0.25))
    return t


def problema_13_72(destinos: list[pathlib.Path]) -> None:
    """El banco Δ-Y de tres unidades de 12 470/7200 V alimentado con 12 470 V de línea, que entrega 60 MVA.

    Los primarios forman la delta en cadena (el borne inferior de cada unidad con el superior de la siguiente, y el
    de la última vuelve por un lazo exterior al de la primera); los secundarios, la estrella con el neutro n.
    """
    paso = 3.2
    xt = 6.5
    with dibujo() as d:
        d.config(margin=0.5)
        unidades = [unidad(xt, 2 * paso - k * paso) for k in range(3)]
        xp = unidades[0].p1[0]
        x_entrada, x_retorno = xp - 3.5, xp - 5.0
        for t_arriba, t_abajo in zip(unidades[:2], unidades[1:], strict=True):
            elm.Line().down().at(t_arriba.p2).to(t_abajo.p1)
        y_tope = unidades[0].p1[1] + 0.7
        y_piso = unidades[2].p2[1] - 0.7
        elm.Line().down().at(unidades[2].p2).toy(y_piso)
        elm.Line().left().tox(x_retorno)
        elm.Line().up().toy(y_tope)
        elm.Line().right().tox(xp)
        elm.Line().down().toy(unidades[0].p1[1])
        nodos = {
            'A': unidades[0].p1,
            'B': (xp, (unidades[0].p2[1] + unidades[1].p1[1]) / 2),
            'C': (xp, (unidades[1].p2[1] + unidades[2].p1[1]) / 2),
        }
        for nombre, punto in nodos.items():
            elm.Dot().at(punto)
            elm.Line().left().at(punto).tox(x_entrada)
            elm.Dot(open=True).label(nombre, loc='left', fontsize=24)
        corriente(d, (x_entrada + 0.6, nodos['A'][1]), 'right', '$I_{LP}$', loc='bot', largo=0.7)
        # Secundarios en estrella: el borne con punto a la fase, el otro al neutro común.
        xs = unidades[0].s1[0]
        x_salida, x_neutro = xs + 3.0, xs + 4.5
        for fase, t in zip('abc', unidades, strict=True):
            elm.Line().right().at(t.s1).tox(x_salida)
            elm.Dot(open=True).label(fase, loc='right', fontsize=24)
            elm.Line().right().at(t.s2).tox(x_neutro)
        elm.Line().down().at((x_neutro, unidades[0].s2[1])).toy(unidades[2].s2[1])
        for t in unidades:
            elm.Dot().at((x_neutro, t.s2[1]))
        elm.Line().right().at((x_neutro, unidades[2].s2[1])).length(0.8)
        elm.Dot(open=True).label('n', loc='right', fontsize=24)
        corriente(d, (xs + 0.7, unidades[0].s1[1]), 'right', '$I_{LS}$', loc='bot', largo=0.7)
        elm.Label().at((xt + 0.75, y_tope + 0.2)).label('12 470/7200 V', fontsize=20)
        secundario(x_entrada - 0.4, y_tope + 1.0, 'línea de 12 470 V', fontsize=20)
        secundario(x_salida + 0.4, y_piso - 0.6, 'a la carga de 60 MVA', fontsize=20)
        secundario(xt + 0.75, y_piso - 1.35, 'banco Δ-Y de tres unidades ideales', fontsize=20)
    guardar(d, destinos, 'esquema-problema-13-72')


def problema_13_85(destinos: list[pathlib.Path]) -> None:
    """El amplificador de 7.2 kΩ de salida acoplado al altavoz de 8 Ω por un transformador de 3000 vueltas."""
    alto = 4.5
    xt = 7.0
    with dibujo() as d:
        fuente(0, alto, '$\\mathbf{V}_s$')
        elm.Line().right().at((0, alto)).length(1)
        elm.Resistor().right().label('7.2 kΩ', loc='top')
        elm.Line().right().tox(xt)
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('3000 : $N_2$', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        carga(t.s1[0] + 3, alto, elm.Resistor, '8 Ω')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(2.0, -0.7, 'amplificador', fontsize=NOTA_PT)
        secundario(t.s1[0] + 3, -0.7, 'altavoz', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-85')


def problema_13_86(destinos: list[pathlib.Path]) -> None:
    """El transformador de 2400 y 48 vueltas con la carga de 3 Ω, visto desde los bornes del primario."""
    alto = 4.5
    xt = 4.0
    with dibujo() as d:
        elm.Dot(open=True).at((0, alto))
        elm.Line().right().tox(xt)
        elm.Dot(open=True).at((0, 0))
        elm.Arrow(headwidth=0.3, headlength=0.4).right().at((-0.2, alto / 2)).length(1.6).label(
            '$\\mathbf{Z}_{ref}$', loc='top'
        )
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('2400 : 48', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        carga(t.s1[0] + 3, alto, elm.Resistor, '3 Ω')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal; vueltas del primario y del secundario', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-86')


def problema_13_87(destinos: list[pathlib.Path]) -> None:
    """La antena de 75 Ω acoplada al receptor de 300 Ω por un transformador ideal 1:n."""
    alto = 4.5
    xt = 7.0
    with dibujo() as d:
        fuente(0, alto, '$\\mathbf{V}_s$')
        elm.Line().right().at((0, alto)).length(1)
        elm.Resistor().right().label('75 Ω', loc='top')
        elm.Line().right().tox(xt)
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('$1 : n$', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 3)
        carga(t.s1[0] + 3, alto, elm.Resistor, '300 Ω')
        elm.Line().left().at((t.s1[0] + 3, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(2.0, -0.7, 'antena', fontsize=NOTA_PT)
        secundario(t.s1[0] + 3, -0.7, 'receptor', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-87')


def problema_13_88(destinos: list[pathlib.Path]) -> None:
    """El transformador reductor ideal con n = 0.1, 2.5 A rms en el primario y 12.6 V rms en la carga resistiva."""
    alto = 4.5
    xt = 5.0
    with dibujo() as d:
        fuente(0, alto, '$\\mathbf{V}_1$')
        elm.Line().right().at((0, alto)).tox(xt)
        corriente(d, (1.4, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('$n = 0.1$', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 4)
        corriente(d, (t.s1[0] + 0.5, alto), 'right', '$\\mathbf{I}_2$', loc='bot')
        carga(t.s1[0] + 4, alto, elm.Resistor, '$R$')
        elm.Line().left().at((t.s1[0] + 4, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal', fontsize=NOTA_PT)
        secundario(1.6, -0.7, '$I_1 = 2.5$ A rms', fontsize=NOTA_PT)
        secundario(t.s1[0] + 4, -0.7, '12.6 V rms en $R$', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-88')


def problema_13_92(destinos: list[pathlib.Path]) -> None:
    """La línea de 4800 V rms, el transformador de 1200 y 28 vueltas y la carga de 10 Ω."""
    alto = 4.5
    xt = 5.0
    with dibujo() as d:
        fuente(0, alto, '4800 V rms')
        elm.Line().right().at((0, alto)).tox(xt)
        corriente(d, (1.4, alto), 'right', '$\\mathbf{I}_1$', loc='bot')
        t = transformador(xt, alto)
        elm.Label().at((xt + 0.5, alto + 0.45)).label('1200 : 28', fontsize=20)
        elm.Line().right().at((t.s1[0], alto)).tox(t.s1[0] + 4)
        corriente(d, (t.s1[0] + 0.5, alto), 'right', '$\\mathbf{I}_2$', loc='bot')
        carga(t.s1[0] + 4, alto, elm.Resistor, '10 Ω')
        elm.Line().left().at((t.s1[0] + 4, 0)).tox(t.s2[0])
        elm.Line().left().at((t.p2[0], 0)).tox(0)
        secundario(xt + 0.5, -0.7, 'ideal; vueltas del primario y del secundario', fontsize=NOTA_PT)
    guardar(d, destinos, 'esquema-problema-13-92')


def main() -> None:
    """Dibuja los esquemas en cada carpeta de salida."""
    destinos = [pathlib.Path(a) for a in sys.argv[1:]]
    for carpeta in destinos:
        carpeta.mkdir(parents=True, exist_ok=True)
    problemas = (
        problema_13_3,
        problema_13_37,
        problema_13_38,
        problema_13_39,
        problema_13_40,
        problema_13_66,
        problema_13_67,
        problema_13_72,
        problema_13_85,
        problema_13_86,
        problema_13_87,
        problema_13_88,
        problema_13_92,
    )
    for problema in problemas:
        problema(destinos)


if __name__ == '__main__':
    main()
