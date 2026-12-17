"""Soluciones de los problemas de fin de capítulo del capítulo 2, «Leyes básicas».

Cada función problema_2_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia y «X(+a, −b)» indica la polaridad marcada de un elemento. Las redes resistivas que no se reducen a mano se
resuelven con análisis nodal (_nodal) y su resistencia equivalente se mide inyectando 1 A (_req).

Las transformaciones estrella-delta usan la notación del libro: R1, R2 y R3 son los brazos de la estrella en los
terminales a, b y c, y Ra, Rb y Rc son los lados de la delta opuestos a esos terminales (Ra entre b y c, Rb entre c
y a, Rc entre a y b).
"""

import itertools
import math

import numpy as np

TITULO = 'Leyes básicas'
ARCHIVO = 'cap02-leyes-basicas'
SECCIONES = {
    '2.2': range(1, 5),
    '2.3': range(5, 8),
    '2.4': range(8, 26),
    '2.5 y 2.6': range(26, 48),
    '2.7': range(48, 58),
    '2.8': range(58, 76),
    'Mayor extensión': range(76, 84),
}
PROBLEMAS = range(1, 84)

RHO_SILICIO = 6.4e2  # resistividad del silicio, en Ω·m (tabla 2.1)


def _par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def _nodal(ramas, inyecciones, referencia='0'):
    """Tensiones de nodo de una red de resistores alimentada por fuentes de corriente.

    ramas: [(nodo1, nodo2, R)]; inyecciones: {nodo: corriente que entra al nodo, en A}. Devuelve {nodo: tensión}
    respecto de la referencia, resolviendo G·v = i.
    """
    nodos = sorted({n for a, b, _ in ramas for n in (a, b)} - {referencia})
    indice = {n: k for k, n in enumerate(nodos)}
    G = np.zeros((len(nodos), len(nodos)))
    for a, b, r in ramas:
        for n, m in ((a, b), (b, a)):
            if n in indice:
                G[indice[n], indice[n]] += 1.0 / r
                if m in indice:
                    G[indice[n], indice[m]] -= 1.0 / r
    i = np.zeros(len(nodos))
    for n, corriente in inyecciones.items():
        i[indice[n]] += corriente
    v = np.linalg.solve(G, i)
    return {referencia: 0.0, **{n: float(v[k]) for n, k in indice.items()}}


def _req(ramas, a, b):
    """Resistencia equivalente entre los nodos a y b: tensión que produce 1 A inyectado en a y extraído en b."""
    return _nodal(ramas, {a: 1.0}, referencia=b)[a]


def _lazos(ramas):
    """Nodos, ramas y lazos independientes (l = b − n + 1) de un grafo conexo dado por sus ramas."""
    n = len({x for rama in ramas for x in rama})
    b = len(ramas)
    return n, b, b - n + 1


def estrella_a_delta(r1, r2, r3):
    """Delta (Ra, Rb, Rc) equivalente a la estrella (R1, R2, R3): Ra = (R1R2 + R2R3 + R3R1)/R1, etc."""
    suma = r1 * r2 + r2 * r3 + r3 * r1
    return suma / r1, suma / r2, suma / r3


def delta_a_estrella(ra, rb, rc):
    """Estrella (R1, R2, R3) equivalente a la delta (Ra, Rb, Rc): R1 = RbRc/(Ra + Rb + Rc), etc."""
    suma = ra + rb + rc
    return rb * rc / suma, rc * ra / suma, ra * rb / suma


# --- Sección 2.2: ley de Ohm ---


def problema_2_1():
    """Corriente en un resistor de 5 kΩ con 16 V aplicados."""
    return {'i [mA]': 16.0 / 5e3 * 1e3, 'metodo': 'Ley de Ohm: i = v/R.'}


def problema_2_2():
    """Resistencia en caliente de una lámpara de 60 W a 120 V."""
    return {'R [Ω]': 120.0**2 / 60.0, 'metodo': 'p = v²/R, así que R = v²/p con los valores nominales.'}


def problema_2_3():
    """Radio de una barra cilíndrica de silicio de 4 cm de largo y 240 Ω.

    Planteo: R = ρL/(πr²), con la resistividad del silicio de la tabla 2.1 (6.4×10² Ω·m), y se despeja r.
    """
    r = math.sqrt(RHO_SILICIO * 0.04 / (math.pi * 240.0))
    return {'r [cm]': r * 100, 'metodo': 'R = ρL/A con A = πr²; ρ del silicio de la tabla 2.1.'}


def problema_2_4():
    """Fuente de 3 V que un interruptor conecta a 100 Ω (posición 1) o a 150 Ω (posición 2)."""
    return {
        'a) i [mA]': 3.0 / 100.0 * 1e3,
        'b) i [mA]': 3.0 / 150.0 * 1e3,
        'metodo': 'Ley de Ohm con el único resistor conectado en cada posición.',
    }


# --- Sección 2.3: nodos, ramas y lazos ---

# Figura 2.69 en una grilla: x = 0…3 a lo ancho, y = 0 (abajo), 1 (techo de los cuadros), 2 (vértice).
RAMAS_2_5 = [
    ((0, 0), (1, 0)), ((1, 0), (2, 0)), ((2, 0), (3, 0)),
    ((0, 1), (1, 1)), ((1, 1), (2, 1)), ((2, 1), (3, 1)),
    ((0, 0), (0, 1)), ((1, 0), (1, 1)), ((2, 0), (2, 1)), ((3, 0), (3, 1)),
    ((0, 1), (1, 0)), ((2, 1), (3, 0)),
    ((1, 1), (2, 2)), ((2, 2), (3, 1)), ((2, 1), (2, 2)),
]  # fmt: skip


def problema_2_5():
    """Nodos, ramas y lazos del grafo de la figura 2.69.

    El grafo son tres cuadros en fila (el primero y el tercero con una diagonal) y un triángulo apoyado sobre el
    segundo y el tercero, con una línea vertical desde su vértice. Cada segmento entre dos vértices es una rama.
    """
    n, b, lazos = _lazos(RAMAS_2_5)
    return {
        'nodos': n,
        'ramas': b,
        'lazos independientes': lazos,
        'metodo': 'Conteo de vértices y segmentos; l = b − n + 1.',
        'nota': 'Se cuenta como nodo todo vértice del dibujo, incluida la esquina inferior izquierda, donde se unen '
        'sólo dos ramas; si se la fusiona con sus dos ramas quedan 8 nodos, 14 ramas y los mismos 7 lazos.',
    }


# Figura 2.70: los 8 nodos marcados con punto. T y B son los vértices superior e inferior; UL, UR, LL y LR, los cruces
# con las líneas horizontales; L y R, los cruces laterales. Las puntas sin punto son esquinas dentro de una rama.
RAMAS_2_6 = [
    ('T', 'UL'), ('UL', 'L'), ('L', 'LL'), ('LL', 'LR'), ('LR', 'R'), ('R', 'UR'), ('UR', 'T'),  # hacia arriba
    ('L', 'UL'), ('UL', 'UR'), ('UR', 'R'), ('L', 'LL'), ('LL', 'B'), ('R', 'LR'), ('LR', 'B'),  # hacia abajo
    ('T', 'B'),  # conductor exterior
]  # fmt: skip


def problema_2_6():
    """Ramas y nodos del grafo de la figura 2.70: estrella de seis puntas con un conductor exterior.

    Los nodos son los ocho puntos marcados; una rama es cada camino entre dos de ellos, aunque doble en una punta.
    """
    n, b, lazos = _lazos(RAMAS_2_6)
    return {
        'ramas': b,
        'nodos': n,
        'lazos independientes': lazos,
        'metodo': 'Conteo de caminos entre los nodos marcados; l = b − n + 1.',
        'nota': 'Las cuatro puntas laterales no tienen punto y se toman como esquinas de una rama. Si se las contara '
        'como nodos, habría 12 nodos y 19 ramas, con los mismos 8 lazos independientes.',
    }


def problema_2_7():
    """Ramas y nodos del circuito de la figura 2.71.

    Elementos: fuente de 12 V, 1 Ω, 8 Ω, 4 Ω, 5 Ω y fuente de 2 A. Nodos: el borne + de la fuente con el 1 Ω, la unión
    1 Ω–8 Ω–4 Ω, la unión 4 Ω–5 Ω–2 A y el conductor inferior.
    """
    ramas = [('a', '0'), ('a', 'b'), ('b', '0'), ('b', 'c'), ('c', '0'), ('c', '0')]
    n, b, _ = _lazos(ramas)
    return {'ramas': b, 'nodos': n, 'metodo': 'Una rama por elemento; un nodo por cada unión de elementos.'}


# --- Sección 2.4: leyes de Kirchhoff ---


def problema_2_8():
    """LCK en la figura 2.72.

    Nodos A (arriba a la izquierda), N (interior), P (abajo a la izquierda) y Q (abajo a la derecha). Corrientes:
    P→A 8 mA, A→Q 12 mA (por el contorno), Q→P 9 mA, A→N i1, P→N i2, N→Q i3.
    """
    i1 = 8.0 - 12.0  # nodo A: 8 = 12 + i1
    i3 = 9.0 - 12.0  # nodo Q: 12 + i3 = 9
    i2 = i3 - i1  # nodo N: i1 + i2 = i3
    return {'i1 [mA]': i1, 'i2 [mA]': i2, 'i3 [mA]': i3, 'metodo': 'LCK en los nodos A, Q y N, en ese orden.'}


def problema_2_9():
    """LCK en la figura 2.73.

    Nodos: esquinas superiores TL y TR, A y B en el medio, esquinas inferiores BL y C. Corrientes: TR→TL 8 A, A→TL 2 A,
    TL→BL 10 A (arco izquierdo), BL→A i1, A→B 12 A, B→TR i2, B→C 14 A, C→BL 4 A, C→TR i3 (arco derecho).
    """
    i1 = 2.0 + 12.0  # nodo A
    i2 = 12.0 - 14.0  # nodo B
    i3 = 8.0 - i2  # nodo TR
    return {'i1 [A]': i1, 'i2 [A]': i2, 'i3 [A]': i3, 'metodo': 'LCK en los nodos A, B y TR.'}


def problema_2_10():
    """LCK en la figura 2.74: tres nodos (arriba T, izquierda L, derecha R) unidos por cinco ramas.

    Corrientes: L→T 4 A, T→L i1, T→R i2, R→T −2 A, L→R 3 A.
    """
    i1 = 4.0 + 3.0  # nodo L: entra i1, salen 4 y 3
    i2 = -2.0 - 3.0  # nodo R: entran 3 e i2, sale −2
    return {'i1 [A]': i1, 'i2 [A]': i2, 'metodo': 'LCK en los nodos izquierdo y derecho.'}


def problema_2_11():
    """LTK en la figura 2.75: dos mallas con un elemento central de 5 V (+ arriba).

    Malla izquierda: V1 (+ arriba) y 1 V (+ a la izquierda) arriba; malla derecha: 2 V (+ a la izquierda) arriba y V2.
    """
    return {'V1 [V]': 1.0 + 5.0, 'V2 [V]': 5.0 - 2.0, 'metodo': 'LTK en cada malla: V1 = 1 + 5; 5 = 2 + V2.'}


def problema_2_12():
    """LTK en la figura 2.76.

    Con el conductor inferior como referencia: 20V(+a), 25V(−a, +b), 10V(+b, −c), v1(+c), v2(+c, −d), 15V(+b, −d),
    v3(+d).
    """
    a = 20.0
    b = a + 25.0
    c = b - 10.0
    d = b - 15.0
    return {'v1 [V]': c, 'v2 [V]': c - d, 'v3 [V]': d, 'metodo': 'LTK recorriendo los elementos desde la referencia.'}


def problema_2_13():
    """LCK en la figura 2.77.

    Nodos TL, n2, n3, TR en la fila superior y 0 abajo. Corrientes: 0→TL I1, n2→TL I2, TL→TR 2 A, n2→n3 7 A,
    TR→n3 I4, n2→0 3 A, n3→0 I3, TR→0 4 A.
    """
    i4 = 2.0 - 4.0  # nodo TR
    i3 = 7.0 + i4  # nodo n3
    i2 = -7.0 - 3.0  # nodo n2: no entra corriente conocida
    i1 = 2.0 - i2  # nodo TL
    return {
        'I1 [A]': i1,
        'I2 [A]': i2,
        'I3 [A]': i3,
        'I4 [A]': i4,
        'metodo': 'LCK en los nodos TR, n3, n2 y TL.',
    }


def problema_2_14():
    """LTK en la figura 2.78.

    Nodos T (arriba), ML, MC, MR (fila del medio) y 0 (abajo). Elementos: 3V(+T, −ML), 4V(−ML, +0), V3(+ML, −MC),
    V1(+T, −MC), V4(+MC, −0), 2V(+MC, −MR), V2(−T, +MR), 5V(+MR, −0).
    """
    mr = 5.0
    mc = mr + 2.0
    ml = -4.0
    t = ml + 3.0
    return {
        'V1 [V]': t - mc,
        'V2 [V]': mr - t,
        'V3 [V]': ml - mc,
        'V4 [V]': mc,
        'metodo': 'LTK: potenciales de nodo recorriendo fuentes conocidas desde la referencia.',
    }


def problema_2_15():
    """Figura 2.79: 12 V, 12 Ω (v), elemento de 2 V con corriente ix, elemento de 8 V y fuente dependiente 3ix.

    Nodos: a = 12 V; n = 2 V (borne + del elemento de 2 V); 8V(+n, −m); 3ix(+m). La malla derecha fija ix.
    """
    n = 2.0
    ix = (n - 8.0) / 3.0  # LTK en la malla derecha: 2 = 8 + 3ix
    return {'v [V]': 12.0 - n, 'ix [A]': ix, 'metodo': 'LTK en las mallas izquierda (v = 12 − 2) y derecha.'}


def problema_2_16():
    """Figura 2.80: 9 V y 3 V (ambas con + arriba) unidas por 6 Ω y 2 Ω; Vo en la unión de los resistores."""
    i = (9.0 - 3.0) / (6.0 + 2.0)
    return {'Vo [V]': 9.0 - 6.0 * i, 'metodo': 'LTK en la única malla: i = 6/8 A; Vo = 9 − 6i.'}


def problema_2_17():
    """Figura 2.81, referencia en el nodo inferior izquierdo.

    24V(+TL); v1 de TL (+) a TR; v2 de la referencia (+) a TR; v3 de TR (+) a BR; 10V(+TR, −BR); 12V(−ref, +BR).
    """
    tl, br = 24.0, 12.0
    tr = br + 10.0
    return {'v1 [V]': tl - tr, 'v2 [V]': -tr, 'v3 [V]': tr - br, 'metodo': 'LTK por las fuentes desde la referencia.'}


def problema_2_18():
    """Figura 2.82: malla con 30 V, 3 Ω, fuente de 10 V (+ hacia a), 5 Ω y 8 V (+ arriba); I baja por los 8 V."""
    i = (30.0 + 10.0 - 8.0) / (3.0 + 5.0)
    return {'I [A]': i, 'Vab [V]': 8.0 + 5.0 * i, 'metodo': 'LTK en la malla; Vab por la rama de 5 Ω y 8 V.'}


def problema_2_19():
    """Figura 2.83: malla con 12 V (+ arriba), 10 V (+ izquierda), 3 Ω con I hacia abajo y −8 V (+ izquierda) abajo.

    LTK en sentido horario: 12 − 10 − 3I + (−8) = 0. Potencias suministradas: v·i con la corriente saliendo por el +.
    """
    i = (12.0 - 10.0 - 8.0) / 3.0
    return {
        'I [A]': i,
        'p 3 Ω [W]': 3.0 * i**2,
        'p sum. 12 V [W]': 12.0 * i,
        'p sum. 10 V [W]': -10.0 * i,
        'p sum. −8 V [W]': -8.0 * i,
        'metodo': 'LTK en la malla; p = v·i con la convención de fuente.',
        'nota': 'Una potencia suministrada negativa indica que la fuente absorbe: la de 12 V se carga.',
    }


def problema_2_20():
    """Figura 2.84: 36 V, 4 Ω e io, y una fuente de tensión controlada 5io (+ arriba)."""
    return {'io [A]': 36.0 / (4.0 + 5.0), 'metodo': 'LTK: 36 = 4io + 5io.'}


def problema_2_21():
    """Figura 2.85: 15 V, 1 Ω, fuente controlada 2Vx (+ a la izquierda), 5 Ω (Vx) y 2 Ω en serie."""
    i = 15.0 / (1.0 + 2.0 * 5.0 + 5.0 + 2.0)  # 15 = i + 2(5i) + 5i + 2i
    return {'Vx [V]': 5.0 * i, 'metodo': 'LTK en la malla con Vx = 5i.'}


def problema_2_22():
    """Figura 2.86: 6 Ω de TL a 0; 4 Ω de TL a M (Vo, + en TL); 10 A y 2Vo entrando a M desde 0.

    La corriente 10 + 2Vo recorre 4 Ω de M a TL y vuelve por 6 Ω, así que Vo = −4(10 + 2Vo).
    """
    vo = -40.0 / 9.0
    i = 10.0 + 2.0 * vo
    vm = 10.0 * i
    return {
        'Vo [V]': vo,
        'p absorbida 2Vo [W]': -vm * 2.0 * vo,
        'metodo': 'LCK en M y ley de Ohm en el lazo de 4 Ω y 6 Ω.',
        'nota': 'La fuente controlada entrega −98.8 W: absorbe 98.8 W.',
    }


def problema_2_23():
    """Figura 2.87: 6 A en A; 2 Ω A–0; 1 Ω A–B (vx); 4 Ω + (3 Ω ∥ 6 Ω) de B a 0; 1.2 Ω + (8 Ω ∥ 12 Ω) de B a 0."""
    r_b = _par(4.0 + _par(3.0, 6.0), 1.2 + _par(8.0, 12.0))
    va = 6.0 * _par(2.0, 1.0 + r_b)
    i1 = va / (1.0 + r_b)
    vb = va - i1
    i_c = vb / (1.2 + _par(8.0, 12.0))
    vc = vb - 1.2 * i_c
    return {'vx [V]': i1 * 1.0, 'p 12 Ω [W]': vc**2 / 12.0, 'metodo': 'Reducción serie-paralelo y divisores.'}


def ganancia_2_24(alfa, r1, r2, r3, r4):
    """Vo/Vs de la figura 2.88: Io = Vs/(R1 + R2) y αIo baja por R3 ∥ R4."""
    return -alfa * _par(r3, r4) / (r1 + r2)


def problema_2_24():
    """Figura 2.88: Vs con R1 y R2 en serie (corriente Io); fuente αIo hacia abajo en paralelo con R3 y R4 (Vo)."""
    return {
        'Vo/Vs': r'$-\dfrac{\alpha R_3 R_4}{(R_1+R_2)(R_3+R_4)}$',
        'α (R iguales, Vo/Vs = −10)': 10.0 / abs(ganancia_2_24(1.0, 1.0, 1.0, 1.0, 1.0)),
        'metodo': 'Io por la malla izquierda; Vo = −αIo·(R3 ∥ R4). Con R iguales, Vo/Vs = −α/4.',
    }


def problema_2_25():
    """Figura 2.89: 5 mA en 10 kΩ (Vo); fuente controlada 0.01Vo en paralelo con 5 kΩ y 20 kΩ."""
    vo = 5e-3 * 10e3
    v = 0.01 * vo * _par(5e3, 20e3)
    return {
        'i 20 kΩ [A]': v / 20e3,
        'v 20 kΩ [V]': v,
        'p 20 kΩ [W]': v**2 / 20e3,
        'metodo': 'Ley de Ohm en la red izquierda; divisor en la derecha.',
        'nota': 'La ganancia 0.01 de la fuente controlada se toma en A/V.',
    }


# --- Secciones 2.5 y 2.6: resistores en serie y en paralelo ---


def problema_2_26():
    """Figura 2.90: 2, 4, 8 y 16 Ω en paralelo; por el de 16 Ω circulan 2 A; ix es la corriente total."""
    v = 2.0 * 16.0
    ix = v * sum(1.0 / r for r in (2.0, 4.0, 8.0, 16.0))
    return {'ix [A]': ix, 'p total [W]': v * ix, 'metodo': 'v = 16·io común a todos; ix = Σ v/R; p = v·ix.'}


def problema_2_27():
    """Figura 2.91: 16 V sobre 4 Ω (Vo) y 6 Ω en serie."""
    return {'Vo [V]': 16.0 * 4.0 / (4.0 + 6.0), 'metodo': 'Divisor de tensión.'}


def problema_2_28():
    """Figura 2.92: 40 V, 14 Ω (v1) en serie con 15 Ω (v2) ∥ 10 Ω (v3)."""
    rp = _par(15.0, 10.0)
    i = 40.0 / (14.0 + rp)
    return {'v1 [V]': 14.0 * i, 'v2 [V]': rp * i, 'v3 [V]': rp * i, 'metodo': 'Reducción serie-paralelo y Ohm.'}


def _escalera(serie, paralelo, final):
    """Resistencia de entrada de una escalera: serie[k] y luego paralelo[k], cerrada por el resistor final."""
    r = final
    for rs, rp in zip(reversed(serie), reversed(paralelo), strict=True):
        r = rs + _par(rp, r)
    return r


def problema_2_29():
    """Figura 2.93: escalera de resistores de 1 Ω (serie, paralelo, serie, paralelo, serie, paralelo al final)."""
    return {'Req [Ω]': _escalera([1.0, 1.0], [1.0, 1.0], 1.0 + 1.0), 'metodo': 'Reducción desde el extremo.'}


def problema_2_30():
    """Figura 2.94: 6 Ω en serie, 2 Ω en paralelo, 6 Ω en serie y 2 Ω al final."""
    return {'Req [Ω]': 6.0 + _par(2.0, 6.0 + 2.0), 'metodo': 'Reducción desde el extremo: 6 + 2 ∥ 8.'}


def problema_2_31():
    """Figura 2.95: 40 V y 3 Ω (i1) alimentan 4 Ω (i2), 1 Ω (i4) y 2 Ω (i5) en paralelo; i3 = i4 + i5."""
    rp = _par(4.0, 1.0, 2.0)
    i1 = 40.0 / (3.0 + rp)
    v = i1 * rp
    return {
        'i1 [A]': i1,
        'i2 [A]': v / 4.0,
        'i3 [A]': v / 1.0 + v / 2.0,
        'i4 [A]': v / 1.0,
        'i5 [A]': v / 2.0,
        'metodo': 'Reducción serie-paralelo; Ohm en cada rama.',
    }


def problema_2_32():
    """Figura 2.96: 20 A alimentan 10 Ω (i4), 40 Ω (i3), 20 Ω (i2) y 30 Ω (i1), los cuatro en paralelo."""
    v = 20.0 * _par(10.0, 40.0, 20.0, 30.0)
    return {
        'i1 [A]': v / 30.0,
        'i2 [A]': v / 20.0,
        'i3 [A]': v / 40.0,
        'i4 [A]': v / 10.0,
        'metodo': 'Los cuatro resistores van del nodo central a la referencia: divisor de corriente.',
    }


def problema_2_33():
    """Figura 2.97 (conductancias): 9 A en 1 S (v); 4 S (i) a un nodo con 2 S; 6 S y 3 S en serie a la referencia."""
    g_b = 2.0 + 6.0 * 3.0 / (6.0 + 3.0)
    g_rama = 4.0 * g_b / (4.0 + g_b)
    v = 9.0 / (1.0 + g_rama)
    return {
        'v [V]': v,
        'i [A]': v * g_rama,
        'metodo': 'Conductancias: en paralelo se suman; en serie, G1G2/(G1 + G2).',
    }


def problema_2_34():
    """Figura 2.98: 12 V; 20 Ω serie; 40 Ω; 8 Ω arriba y 12 Ω abajo; 40 Ω; 10 Ω, 20 Ω y 10 Ω cerrando el lazo."""
    req = 20.0 + _par(40.0, 8.0 + 12.0 + _par(40.0, 10.0 + 20.0 + 10.0))
    return {'Req [Ω]': req, 'p [W]': 12.0**2 / req, 'metodo': 'Reducción desde el extremo; p = V²/Req.'}


def problema_2_35():
    """Figura 2.99: 50 V; 70 Ω y 20 Ω en serie, 30 Ω y 5 Ω (Vo) en serie, con un cable (Io) entre los puntos medios."""
    vo = 50.0 * _par(20.0, 5.0) / (_par(70.0, 30.0) + _par(20.0, 5.0))
    io = (50.0 - vo) / 70.0 - vo / 20.0
    return {
        'Vo [V]': vo,
        'Io [A]': io,
        'metodo': 'El cable une los puntos medios: (70 ∥ 30) en serie con (20 ∥ 5); LCK.',
    }


def problema_2_36():
    """Figura 2.100: 15 V, 10 Ω (i) a A; 25 Ω + (60 Ω ∥ 20 Ω) de A a 0; 24 Ω a B; 20 Ω y 50 Ω + 30 Ω (Vo) de B a 0."""
    r_b = _par(20.0, 50.0 + 30.0)
    r_a = _par(25.0 + _par(60.0, 20.0), 24.0 + r_b)
    i = 15.0 / (10.0 + r_a)
    va = i * r_a
    vb = va * r_b / (24.0 + r_b)
    return {'i [A]': i, 'Vo [V]': vb * 30.0 / 80.0, 'metodo': 'Reducción serie-paralelo y divisores de tensión.'}


def problema_2_37():
    """Figura 2.101: 20 V, R (10 V), 10 Ω y una fuente de 30 V con el + abajo, todo en serie."""
    i = (20.0 - 10.0 + 30.0) / 10.0
    return {'R [Ω]': 10.0 / i, 'metodo': 'LTK da la corriente: 20 − 10 − 10i + 30 = 0; R = 10 V/i.'}


def problema_2_38():
    """Figura 2.102: 40 V y 5 Ω (io) a A; de A a 0: 15 Ω, 60 Ω y (6 Ω ∥ 12 Ω) + (20 Ω ∥ 80 Ω)."""
    req = 5.0 + _par(15.0, 60.0, _par(6.0, 12.0) + _par(20.0, 80.0))
    return {'Req [Ω]': req, 'io [A]': 40.0 / req, 'metodo': 'Reducción serie-paralelo; io = 40/Req.'}


def problema_2_39():
    """Figura 2.103.

    a) Entre los terminales T y B: 2 kΩ de T a M, 1 kΩ de M a T (por el conductor derecho), 2 kΩ de M a B y 1 kΩ de
    T a B. b) 4 kΩ del terminal A a N (N unido al terminal inferior), 6 kΩ de A a C, 12 kΩ de N a C y 12 kΩ de C al
    terminal inferior.
    """
    return {
        'a) Req [kΩ]': _par(_par(2.0, 1.0) + 2.0, 1.0),
        'b) Req [kΩ]': _par(4.0, 6.0 + _par(12.0, 12.0)),
        'metodo': 'Se identifican los nodos que unen los conductores y se reduce serie-paralelo.',
    }


def problema_2_40():
    """Figura 2.104: 10 V; escalera 3 Ω serie, 4 Ω, 2 Ω serie, 6 Ω, 1 Ω serie y 2 Ω al final."""
    req = _escalera([3.0, 2.0], [4.0, 6.0], 1.0 + 2.0)
    return {'Req [Ω]': req, 'I [A]': 10.0 / req, 'metodo': 'Reducción desde el extremo; I = 10/Req.'}


def problema_2_41():
    """Figura 2.105: 30 Ω a A; 60 Ω de A a 0; 10 Ω, R y 12 Ω ∥ 12 Ω ∥ 12 Ω en serie de A a 0. Req = 50 Ω."""
    # 30 + 60(R + 14)/(R + 74) = 50  →  60(R + 14) = 20(R + 74)
    r = (20.0 * 74.0 - 60.0 * 14.0) / (60.0 - 20.0)
    return {'R [Ω]': r, 'metodo': 'Req = 30 + 60 ∥ (R + 10 + 4) = 50, despejando R.'}


def problema_2_42():
    """Figura 2.106.

    a) 5 Ω entre a y b, en paralelo con 8 Ω + (20 Ω ∥ 30 Ω). b) 2 Ω de a a P; entre P y Q: 4 Ω, 8 Ω y 5 Ω + 3 Ω;
    entre Q y b: 5 Ω, 10 Ω y 4 Ω.
    """
    return {
        'a) Rab [Ω]': _par(5.0, 8.0 + _par(20.0, 30.0)),
        'b) Rab [Ω]': 2.0 + _par(4.0, 8.0, 5.0 + 3.0) + _par(5.0, 10.0, 4.0),
        'metodo': 'Reducción serie-paralelo.',
        'nota': 'En b los dos tramos verticales del centro, apenas desplazados en el dibujo, se toman como un mismo '
        'nodo, al que llegan 4 Ω, 3 Ω, 8 Ω, 5 Ω, 10 Ω y 4 Ω.',
    }


def problema_2_43():
    """Figura 2.107: a) (5 Ω ∥ 20 Ω) en serie con (10 Ω ∥ 40 Ω); b) 80 Ω ∥ [10 Ω + (60 Ω ∥ 20 Ω ∥ 30 Ω)]."""
    return {
        'a) Rab [Ω]': _par(5.0, 20.0) + _par(10.0, 40.0),
        'b) Rab [Ω]': _par(80.0, 10.0 + _par(60.0, 20.0, 30.0)),
        'metodo': 'Reducción serie-paralelo.',
    }


def problema_2_44():
    """Figura 2.108: a unido por arriba al nodo C; 20 Ω de a a M, 20 Ω de M a C, 10 Ω de M a b y 5 Ω de C a b."""
    return {
        'Rab [Ω]': _par(5.0, _par(20.0, 20.0) + 10.0),
        'metodo': 'El conductor superior pone en paralelo los 20 Ω.',
    }


def problema_2_45():
    """Figura 2.109.

    a) 10 Ω, 40 Ω y (20 Ω ∥ 30 Ω) en paralelo, en serie con 5 Ω y 50 Ω. b) 5 Ω y 15 Ω a los nodos A y B; 25 Ω de A a
    B; 20 Ω de A a M; 30 Ω de A a C; 12 Ω y 60 Ω de M a C; 10 Ω de B a C (C une el lado derecho).
    """
    r_ab = _par(25.0, _par(20.0 + _par(12.0, 60.0), 30.0) + 10.0)
    return {
        'a) Rab [Ω]': _par(10.0, 40.0, _par(20.0, 30.0)) + 5.0 + 50.0,
        'b) Rab [Ω]': 5.0 + r_ab + 15.0,
        'metodo': 'Reducción serie-paralelo, identificando el nodo C del conductor derecho.',
    }


def problema_2_46():
    """Figura 2.110: 48 V y en serie 4 Ω, 20 Ω ∥ 5 Ω, tres de 15 Ω en paralelo, 5 Ω y 24 Ω ∥ 8 Ω."""
    req = 4.0 + _par(20.0, 5.0) + _par(15.0, 15.0, 15.0) + 5.0 + _par(24.0, 8.0)
    return {'I [A]': 48.0 / req, 'metodo': 'Reducción a una sola resistencia en serie (24 Ω); I = 48/Req.'}


def problema_2_47():
    """Figura 2.111: rombo c–d–f–e con 5, 20, 3 y 6 Ω; 10 Ω de d a a; 8 Ω de e a b; un conductor une c con f."""
    return {
        'Rab [Ω]': 10.0 + _par(5.0, 20.0) + _par(6.0, 3.0) + 8.0,
        'metodo': 'El conductor c–f pone en paralelo 5 ∥ 20 y 6 ∥ 3; luego todo en serie.',
    }


# --- Sección 2.7: transformaciones estrella-delta ---


def problema_2_48():
    """Estrella a delta: a) brazos de 10 Ω en a, b y c; b) brazos de 30 Ω en a, 20 Ω en b y 50 Ω en c."""
    ra_a, rb_a, rc_a = estrella_a_delta(10.0, 10.0, 10.0)
    ra_b, rb_b, rc_b = estrella_a_delta(30.0, 20.0, 50.0)
    return {
        'a) Ra (b–c) [Ω]': ra_a,
        'a) Rb (c–a) [Ω]': rb_a,
        'a) Rc (a–b) [Ω]': rc_a,
        'b) Ra (b–c) [Ω]': ra_b,
        'b) Rb (c–a) [Ω]': rb_b,
        'b) Rc (a–b) [Ω]': rc_b,
        'metodo': 'Ra = (R1R2 + R2R3 + R3R1)/R1 y análogas (cada lado de la delta, opuesto a su brazo).',
    }


def problema_2_49():
    """Delta a estrella: a) tres lados de 12 Ω; b) 60 Ω entre a y b, 10 Ω entre b y c, 30 Ω entre c y a."""
    r1_a, r2_a, r3_a = delta_a_estrella(12.0, 12.0, 12.0)
    r1_b, r2_b, r3_b = delta_a_estrella(10.0, 30.0, 60.0)  # Ra = b–c, Rb = c–a, Rc = a–b
    return {
        'a) R1 (a) [Ω]': r1_a,
        'a) R2 (b) [Ω]': r2_a,
        'a) R3 (c) [Ω]': r3_a,
        'b) R1 (a) [Ω]': r1_b,
        'b) R2 (b) [Ω]': r2_b,
        'b) R3 (c) [Ω]': r3_b,
        'metodo': 'R1 = RbRc/(Ra + Rb + Rc) y análogas: producto de los lados que llegan al terminal sobre la suma.',
    }


def problema_2_50():
    """Figura 2.114: 30 mA alimentan un puente de cinco resistores iguales R. La fuente entrega 800 mW."""
    # Puente equilibrado: el R central no conduce y quedan dos ramas de 2R en paralelo, Req = R.
    req_sobre_r = _par(2.0, 2.0)
    return {
        'R [Ω]': 0.8 / (0.03**2 * req_sobre_r),
        'metodo': 'Puente equilibrado: Req = 2R ∥ 2R = R; p = I²Req.',
    }


def problema_2_51():
    """Figura 2.115.

    a) 30 Ω entre a y b, en paralelo con un puente: 10 Ω (a–M1), 20 Ω (a–M2), 10 Ω (M1–M2), 10 Ω (M1–b),
    20 Ω (M2–b). b) 25 Ω de a a A; delta A–M–C con 10 Ω (A–M), 20 Ω (M–C) y 30 Ω (A–C); 5 Ω de M a b, 15 Ω de C a b.
    """
    puente = _par(10.0 + 10.0, 20.0 + 20.0)  # 10/10 = 20/20: equilibrado
    # b: delta (Ra = M–C = 20, Rb = C–A = 30, Rc = A–M = 10) con terminales A, M, C → estrella
    r_a, r_m, r_c = delta_a_estrella(20.0, 30.0, 10.0)
    return {
        'a) Rab [Ω]': _par(30.0, puente),
        'b) Rab [Ω]': 25.0 + r_a + _par(r_m + 5.0, r_c + 15.0),
        'metodo': 'a: puente equilibrado (el 10 Ω central no conduce). b: delta A–M–C a estrella y serie-paralelo.',
    }


RAMAS_2_52 = [
    ('t1', 'A', 1.0), ('A', 'C', 1.0), ('A', 'D', 1.0), ('C', 'D', 1.0), ('C', 'E', 1.0), ('D', 'E', 1.0),
    ('D', 'F', 1.0), ('E', 'F', 1.0), ('E', 'G', 1.0), ('F', 'G', 1.0), ('t2', 'F', 1.0),
]  # fmt: skip


def problema_2_52():
    """Figura 2.116: red de resistores de 1 Ω entre los terminales t1 y t2.

    Nodos: t1–A; A–C y A–D; C–D (diagonal); C–E; D–E; D–F; E–F (diagonal); E–G; F–G; F–t2.
    """
    return {'Req [Ω]': _req(RAMAS_2_52, 't1', 't2'), 'metodo': 'Análisis nodal inyectando 1 A entre los terminales.'}


RAMAS_2_53B = [
    ('a', 'L', 30.0), ('L', 'b', 30.0), ('a', 'R', 30.0), ('R', 'BR', 30.0), ('b', 'M', 30.0), ('M', 'BR', 30.0),
    ('L', 'R', 30.0), ('L', 'M', 30.0), ('R', 'M', 30.0),
]  # fmt: skip


def problema_2_53():
    """Figura 2.117.

    a) 20 Ω de a a A; delta A–P–Q con 30 Ω (A–P), 60 Ω (A–Q) y 10 Ω (P–Q); 40 Ω de P a C, 50 Ω de Q a C; 80 Ω de C
    a b. b) Triángulo de 30 Ω con vértice a, b en un vértice de la base y BR en el otro; L, R y M son los puntos
    medios de los lados, unidos entre sí por otros tres de 30 Ω.
    """
    r_a, r_p, r_q = delta_a_estrella(10.0, 60.0, 30.0)  # Ra = P–Q, Rb = Q–A, Rc = A–P
    return {
        'a) Rab [Ω]': 20.0 + r_a + _par(r_p + 40.0, r_q + 50.0) + 80.0,
        'b) Rab [Ω]': _req(RAMAS_2_53B, 'a', 'b'),
        'metodo': 'a: delta A–P–Q a estrella y serie-paralelo. b: análisis nodal inyectando 1 A.',
    }


def problema_2_54():
    """Figura 2.118: dos secciones en T entre los pares a-b y c-d.

    50 Ω de a a N1, 100 Ω de N1 a b, 150 Ω de N1 a N2, 60 Ω de N2 a c, 100 Ω de N2 a d y 150 Ω de b a d.

    Cada resistencia de entrada se calcula con el otro par de terminales abierto.
    """
    return {
        'a) Rab [Ω]': 50.0 + _par(100.0, 150.0 + 100.0 + 150.0),
        'b) Rcd [Ω]': 60.0 + _par(100.0, 150.0 + 100.0 + 150.0),
        'metodo': 'Con el otro par abierto, el 60 Ω (o el 50 Ω) no conduce: serie-paralelo.',
    }


def problema_2_55():
    """Figura 2.119: 24 V (Io) entre T y 0; 20 Ω (T–L), 60 Ω (T–R), 40 Ω (L–R), 10 Ω (L–0) y 50 Ω + 20 Ω (R–0)."""
    r_t, r_l, r_r = delta_a_estrella(40.0, 60.0, 20.0)  # delta T–L–R: Ra = L–R, Rb = R–T, Rc = T–L
    req = r_t + _par(r_l + 10.0, r_r + 50.0 + 20.0)
    return {'Io [A]': 24.0 / req, 'metodo': 'Delta T–L–R a estrella, reducción serie-paralelo e Io = 24/Req.'}


def problema_2_56():
    """Figura 2.120: 100 V y 16 Ω a A (V); 35 Ω (A–0), 15 Ω (A–B), 30 Ω (A–C), 12 Ω (B–0), 10 Ω (B–C), 20 Ω (C–0)."""
    # Delta A–B–C a estrella: Ra = B–C = 10, Rb = C–A = 30, Rc = A–B = 15
    r_a, r_b, r_c = delta_a_estrella(10.0, 30.0, 15.0)
    r_ab0 = _par(35.0, r_a + _par(r_b + 12.0, r_c + 20.0))
    return {'V [V]': 100.0 * r_ab0 / (16.0 + r_ab0), 'metodo': 'Delta A–B–C a estrella y divisor de tensión.'}


RAMAS_2_57 = [
    ('A', 'B', 2.0), ('A', 'C', 6.0), ('B', 'D', 1.0), ('C', 'D', 12.0), ('C', 'E', 8.0), ('D', 'F', 2.0),
    ('E', 'F', 4.0), ('E', '0', 10.0), ('F', 'H', 3.0), ('0', 'H', 5.0),
]  # fmt: skip


def problema_2_57():
    """Figura 2.121: 20 V y 4 Ω (I) a A; escalera de A a 0 con dos lazos cruzados (ver RAMAS_2_57)."""
    req = 4.0 + _req(RAMAS_2_57, 'A', '0')
    return {
        'Req [Ω]': req,
        'I [A]': 20.0 / req,
        'metodo': 'Análisis nodal inyectando 1 A entre A y la referencia; I = 20/Req.',
    }


# --- Sección 2.8: aplicaciones ---


def problema_2_58():
    """Figura 2.122: Vs con 40 Ω en serie alimenta una lámpara (120 V, 0.75 A) en paralelo con 80 Ω."""
    i = 0.75 + 120.0 / 80.0
    return {'Vs [V]': 120.0 + 40.0 * i, 'metodo': 'LCK en el paralelo con la lámpara a 120 V; LTK en la malla.'}


def problema_2_59():
    """Figura 2.123: lámparas de 30, 40 y 50 W en serie con 100 V."""
    return {
        'I [A]': (30.0 + 40.0 + 50.0) / 100.0,
        'metodo': 'Conservación de la potencia: la fuente entrega 120 W = 100 V·I.',
        'nota': 'Se toman 30, 40 y 50 W como las potencias que las lámparas absorben en este circuito.',
    }


def problema_2_60():
    """Las tres lámparas del 2.59 en paralelo con 100 V."""
    i_serie = problema_2_59()['I [A]']
    resistencias = [p / i_serie**2 for p in (30.0, 40.0, 50.0)]
    return {
        'I 30 W [A]': 100.0 / resistencias[0],
        'I 40 W [A]': 100.0 / resistencias[1],
        'I 50 W [A]': 100.0 / resistencias[2],
        'metodo': 'R = p/I² con la corriente del 2.59; en paralelo cada una recibe 100 V: I = 100/R.',
        'nota': 'Se conservan las resistencias deducidas en el 2.59. Si 30, 40 y 50 W fueran en cambio los valores '
        'nominales a 100 V, las corrientes serían p/100: 0.3, 0.4 y 0.5 A.',
    }


def opciones_2_61():
    """Pares de lámparas posibles: {(tipo, tipo): (R paralelo [Ω], I [A], costo [USD])} con la fuente de 70 W."""
    tipos = {'R1': (80.0, 0.60), 'R2': (90.0, 0.90), 'R3': (100.0, 0.75)}
    opciones = {}
    for x, y in itertools.combinations_with_replacement(tipos, 2):
        r = _par(tipos[x][0], tipos[y][0])
        opciones[x, y] = (r, math.sqrt(70.0 / r), tipos[x][1] + tipos[y][1])
    return opciones


def problema_2_61():
    """Fuente de 70 W con dos lámparas en paralelo elegidas entre 80 Ω (0.60), 90 Ω (0.90) y 100 Ω (0.75 USD).

    La corriente debe quedar en 1.2 A ± 5 % al menor costo. Con potencia fija, I = √(70/R) para el paralelo R.
    """
    validas = {k: v for k, v in opciones_2_61().items() if abs(v[1] - 1.2) <= 0.05 * 1.2}
    eleccion = min(validas, key=lambda k: validas[k][2])
    r, i, costo = validas[eleccion]
    return {
        'lámparas': ' y '.join(eleccion),
        'I [A]': i,
        'costo [USD]': costo,
        'metodo': 'Seis pares posibles: I = √(70/(Rx ∥ Ry)) debe quedar entre 1.14 y 1.26 A; se elige el más barato.',
        'nota': 'La fuente se toma como de potencia fija, 70 W. También cumplen R2 y R3, dos R2 o dos R3, pero '
        'cuestan más; la elección incluye la lámpara de tamaño no estándar.',
    }


def problema_2_62():
    """Figura 2.125: sistema de tres hilos de 110 V + 110 V; carga A de 8 A y carga B de 2 A, 10 h/día, 365 días."""
    p = 110.0 * 8.0 + 110.0 * 2.0
    energia_kwh = p * 10.0 * 365.0 / 1e3
    return {
        'p [W]': p,
        'W [kWh]': energia_kwh,
        'costo anual [USD]': energia_kwh * 0.06,
        'metodo': 'p = Σ v·i; W = p·t; costo = W·tarifa de 6 centavos por kWh.',
    }


def problema_2_63():
    """Amperímetro de 100 Ω y 2 mA a fondo de escala que debe medir 5 A con un resistor en derivación."""
    v = 2e-3 * 100.0
    i_derivacion = 5.0 - 2e-3
    return {
        'R derivación [Ω]': v / i_derivacion,
        'p derivación [W]': v * i_derivacion,
        'metodo': 'En paralelo con el medidor: misma tensión (0.2 V); la derivación lleva el resto de la corriente.',
    }


def problema_2_64():
    """Figura 2.126: 110 V, R fijo y un potenciómetro Rx en serie; ix debe ir de 1 A a 10 A."""
    r = 110.0 / 10.0
    return {
        'R [Ω]': r,
        'Rx [Ω]': 110.0 / 1.0 - r,
        'metodo': 'Con Rx = 0 circula la corriente máxima; con Rx al máximo, la mínima.',
    }


def problema_2_65():
    """Medidor de d'Arsonval de 1 kΩ y 10 mA a fondo de escala para medir 50 V."""
    return {'Rn [Ω]': 50.0 / 10e-3 - 1e3, 'metodo': 'Rn = Vfe/Ife − Rm.'}


def problema_2_66():
    """Voltímetro de 20 kΩ/V con 10 V de fondo de escala, llevado a 50 V con un resistor en serie."""
    i_fe = 1.0 / 20e3
    rn = 50.0 / i_fe - 10.0 / i_fe
    return {
        'a) Rn [kΩ]': rn / 1e3,
        'b) p [mW]': i_fe**2 * rn * 1e3,
        'metodo': 'Ife = 1/(20 kΩ/V) = 50 μA; Rn = 50/Ife − Rm; p = Ife²·Rn.',
    }


def _vo_2_67(r_medidor=math.inf):
    """Vo de la figura 2.127: 2 mA en 5 kΩ ∥ (1 kΩ + 4 kΩ ∥ Rmedidor), en volts."""
    r4 = 4e3 if math.isinf(r_medidor) else _par(4e3, r_medidor)
    i_rama = 2e-3 * 5e3 / (5e3 + 1e3 + r4)
    return i_rama * r4


def problema_2_67():
    """Figura 2.127: 2 mA, 5 kΩ y la rama 1 kΩ + 4 kΩ (Vo); voltímetro de 6 kΩ o de 36 kΩ sobre los 4 kΩ."""
    vo, v6, v36 = _vo_2_67(), _vo_2_67(6e3), _vo_2_67(36e3)
    return {
        'a) Vo [V]': vo,
        "b) Vo' [V]": v6,
        'c) error 6 kΩ [%]': abs(vo - v6) / vo * 100,
        'd) error 36 kΩ [%]': abs(vo - v36) / vo * 100,
        'metodo': 'Divisor de corriente; el voltímetro queda en paralelo con 4 kΩ.',
    }


def problema_2_68():
    """Figura 2.128: 4 V, 16 Ω e I, y 40 Ω ∥ 60 Ω; amperímetro de 1 Ω en serie."""
    i = 4.0 / (16.0 + _par(40.0, 60.0))
    i_med = 4.0 / (16.0 + 1.0 + _par(40.0, 60.0))
    return {
        'a) I [A]': i,
        "b) I' [A]": i_med,
        'c) error [%]': abs(i - i_med) / i * 100,
        'metodo': 'Reducción serie-paralelo con y sin el 1 Ω del amperímetro.',
    }


def problema_2_69():
    """Figura 2.129: Vs = 40 V, Rs = 10 kΩ, R1 = 20 kΩ y R2 (Vo); voltímetro modelado con 100 kΩ en paralelo."""
    resultado = {}
    for inciso, r2 in (('a', 1e3), ('b', 10e3), ('c', 100e3)):
        r2m = _par(r2, 100e3)
        resultado[f'{inciso}) Vo sin medidor [V]'] = 40.0 * r2 / (30e3 + r2)
        resultado[f'{inciso}) Vo con medidor [V]'] = 40.0 * r2m / (30e3 + r2m)
    resultado['metodo'] = 'Divisor de tensión; el medidor pone 100 kΩ en paralelo con R2.'
    return resultado


def problema_2_70():
    """Figura 2.130: 25 V sobre un puente: 8 kΩ arriba y 12 kΩ abajo en a; 15 kΩ arriba y 10 kΩ abajo en b."""
    va = 25.0 * 12.0 / (8.0 + 12.0)
    vb = 25.0 * 10.0 / (15.0 + 10.0)
    return {
        'a) va [V]': va,
        'a) vb [V]': vb,
        'a) vab [V]': va - vb,
        'b) va [V]': 0.0,
        'b) vb [V]': vb - va,
        'b) vo [V]': -va,
        'b) vab [V]': va - vb,
        'metodo': 'Divisores de tensión; al mover la tierra se resta va a todas las tensiones de nodo.',
    }


def problema_2_71():
    """Figura 2.131: Vs = 30 V con R1 = 20 Ω en serie con la carga RL; iL = 1 A."""
    return {'RL [Ω]': 30.0 / 1.0 - 20.0, 'metodo': 'Ley de Ohm en la malla: RL = Vs/iL − R1.'}


RAMAS_2_72 = [('Vo', 'P', 1.0), ('Vo', 'Q', 1.0), ('P', 'Q', 2.0), ('P', '0', 1.0), ('Q', '0', 1.0)]


def problema_2_72():
    """Figura 2.132: 10 V y 1 Ω al nodo Vo, desde el que un puente simétrico de 1 Ω con 2 Ω central va a tierra."""
    r_puente = _par(1.0 + 1.0, 1.0 + 1.0)
    return {
        'Vo [V]': 10.0 * r_puente / (1.0 + r_puente),
        'metodo': 'Puente simétrico (sin corriente en el 2 Ω); divisor.',
    }


def problema_2_73():
    """Figura 2.133: fuente I con un amperímetro (20 Ω) y Rx en serie; un potenciómetro R = 65 Ω en paralelo.

    Al conectar R la lectura cae a la mitad: R toma la misma corriente que la rama del medidor, así que R = 20 + Rx.
    """
    return {'Rx [Ω]': 65.0 - 20.0, 'metodo': 'Divisor de corriente: I/2 en cada rama si R = 20 + Rx.'}


def problema_2_74():
    """Figura 2.134: 6 V, fusible de 0.01 Ω, motor de 20 mΩ y R1, R2, R3 que el selector intercala (5, 3 y 1 A)."""
    r_fijo = 0.01 + 0.02
    r3 = 6.0 / 5.0 - r_fijo
    r2 = 6.0 / 3.0 - r_fijo - r3
    r1 = 6.0 / 1.0 - r_fijo - r3 - r2
    return {
        'R1 [Ω]': r1,
        'R2 [Ω]': r2,
        'R3 [Ω]': r3,
        'metodo': 'Alta: sólo R3; media: R2 + R3; baja: R1 + R2 + R3. R total = 6 V/I menos fusible y motor.',
    }


def ramas_divisor(niveles):
    """Ramas del divisor de las figuras 2.135 (niveles = 1) y 2.136 (niveles = 2), con elementos de 1 Ω.

    Cada nivel abre un nodo en dos por resistores de 1 Ω unidos por otro de 1 Ω; al final, cada salida entra a un
    puente de cuatro resistores de 1 Ω con 1 Ω central, cuyo extremo derecho es b.
    """
    ramas = [('a', 'n', 1.0)]
    hojas = ['n']
    for k in range(niveles):
        nuevas = []
        for h in hojas:
            p, q = f'{h}{k}p', f'{h}{k}q'
            ramas += [(h, p, 1.0), (h, q, 1.0), (p, q, 1.0)]
            nuevas += [p, q]
        hojas = nuevas
    for h in hojas:
        ramas += [
            (h, f'{h}s', 1.0),
            (h, f'{h}i', 1.0),
            (f'{h}s', f'{h}i', 1.0),
            (f'{h}s', 'b', 1.0),
            (f'{h}i', 'b', 1.0),
        ]
    return ramas


def problema_2_75():
    """Figura 2.135: divisor de cuatro salidas con todos los elementos de 1 Ω (ver ramas_divisor)."""
    return {
        'Rab [Ω]': _req(ramas_divisor(1), 'a', 'b'),
        'metodo': 'Cada puente es simétrico (1 Ω): su rama central no conduce y vale 2 ∥ 2 = 1 Ω, nivel por nivel.',
    }


# --- Problemas de mayor extensión ---


def problema_2_76():
    """Figura 2.136: divisor de ocho salidas, un nivel de bifurcación más que el del 2.75, todo de 1 Ω."""
    return {
        'Rab [Ω]': _req(ramas_divisor(2), 'a', 'b'),
        'metodo': 'Puentes simétricos anidados: cada uno vale 1 Ω visto desde su entrada; Rab = 1 + 1.',
    }


ESTANDAR_2_77 = (1.8, 20.0, 300.0, 24e3, 56e3)


def combinaciones_minimas(valores=ESTANDAR_2_77, maximo=5):
    """Resistencias serie-paralelo alcanzables con k resistores: [{valor redondeado: expresión}] para k = 1…maximo.

    Cada valor aparece sólo en el menor k que lo alcanza.
    """
    niveles = {1: {round(v, 9): f'{v:g}' for v in valores}}
    for n in range(2, maximo + 1):
        nuevo = {}
        for k in range(1, n // 2 + 1):
            for (a, ea), (b, eb) in itertools.product(niveles[k].items(), niveles[n - k].items()):
                for v, e in ((a + b, f'({ea} + {eb})'), (a * b / (a + b), f'({ea} ∥ {eb})')):
                    clave = round(v, 9)
                    if all(clave not in niveles[j] for j in range(1, n)) and clave not in nuevo:
                        nuevo[clave] = e
        niveles[n] = nuevo
    return niveles


def problema_2_77():
    """Resistencias de 5 Ω, 311.8 Ω, 40 kΩ y 52.32 kΩ con resistores de 1.8 Ω, 20 Ω, 300 Ω, 24 kΩ y 56 kΩ."""
    return {
        'a) 5 Ω': '20 ∥ 20 ∥ 20 ∥ 20 (4 resistores)',
        'b) 311.8 Ω': '300 + 1.8 + 20 ∥ 20 (4 resistores)',
        'c) 40 kΩ': '24k + 24k ∥ (24k + 24k) (4 resistores)',
        'd) 52.32 kΩ': '56k ∥ 56k + 24k + 300 + 20 (5 resistores)',
        'metodo': 'Búsqueda exhaustiva de combinaciones serie-paralelo con 1, 2, … resistores; la primera exacta.',
        'nota': 'Hay otras combinaciones con el mismo número mínimo de resistores; ninguna usa menos.',
    }


def ganancia_2_78(alfa):
    """vo/vs de la figura 2.137: el cursor pone en cortocircuito la parte αR, queda (1 − α)R a la salida."""
    return (1.0 - alfa) / (2.0 - alfa)


def problema_2_78():
    """Figura 2.137: vs, R en serie y un potenciómetro R a la salida cuyo cursor va a tierra (αR bajo el cursor)."""
    return {
        'vo/vs': r'$\dfrac{1-\alpha}{2-\alpha}$',
        'metodo': 'El cursor unido a tierra anula αR; divisor de tensión entre R y (1 − α)R.',
    }


def problema_2_79():
    """Sacapuntas de 240 mW y 6 V alimentado por una batería de 9 V con un resistor Rx en serie."""
    i = 0.240 / 6.0
    return {'Rx [Ω]': (9.0 - 6.0) / i, 'metodo': 'i = p/v = 40 mA; Rx toma los 3 V restantes.'}


def problema_2_80():
    """Amplificador que entrega 12 W a un altavoz de 10 Ω; se reemplaza por uno de 4 Ω."""
    v2 = 12.0 * 10.0
    return {
        'p 4 Ω [W]': v2 / 4.0,
        'metodo': 'Con la misma tensión de salida, p = v²/R: v² = 120 V².',
        'nota': 'Se modela el amplificador como una fuente de tensión ideal (sin resistencia interna).',
    }


def problema_2_81():
    """Figura 2.140: Vs, R1 en serie y R2 ∥ 5 kΩ (Vo). Se pide Vo/Vs = 0.05 y Req = 40 kΩ vista por la fuente."""
    rp = 0.05 * 40e3  # Vo/Vs = Rp/Req
    r1 = 40e3 - rp
    r2 = 1.0 / (1.0 / rp - 1.0 / 5e3)
    return {'R1 [kΩ]': r1 / 1e3, 'R2 [kΩ]': r2 / 1e3, 'metodo': 'Rp = R2 ∥ 5k = 0.05·Req = 2 kΩ; R1 = Req − Rp.'}


RAMAS_2_82 = [
    ('t4', 'A', 20.0),
    ('t3', 'B', 20.0),
    ('A', 'B', 10.0),
    ('B', 't2', 40.0),
    ('A', 't2', 10.0),
    ('t1', 'A', 80.0),
]


def problema_2_82():
    """Figura 2.141: arreglo con terminales 1 a 4.

    20 Ω del 4 a A y del 3 a B; 10 Ω de A a B; 40 Ω de B al terminal 2; 10 Ω de A al terminal 2; 80 Ω del 1 a A.
    """
    r_a2 = _par(10.0, 10.0 + 40.0)
    r_ab = _par(10.0, 10.0 + 40.0)
    return {
        'a) R12 [Ω]': 80.0 + r_a2,
        'b) R13 [Ω]': 80.0 + r_ab + 20.0,
        'c) R14 [Ω]': 80.0 + 20.0,
        'metodo': 'Los terminales libres no conducen: serie-paralelo entre los dos elegidos.',
        'nota': 'El rectángulo del dibujo es el contorno del encapsulado (la muesca lo indica), no un conductor.',
    }


def red_2_83(r1, r2):
    """Ramas de la figura 2.142 con los dispositivos como resistores (1200 Ω y 1800 Ω) y la batería en Norton."""
    return [
        ('F', '0', 24.0**2 / 0.480),  # dispositivo 2
        ('F', 'M', r1),
        ('M', '0', r2),
        ('M', '0', 9.0**2 / 0.045),  # dispositivo 1
        ('F', '0', 2.0),  # resistencia del fusible, con la fuente de Norton 24 V/2 Ω
    ]


def problema_2_83():
    """Figura 2.142: 24 V y fusible de 2 Ω (60 mA) alimentan dos dispositivos y el divisor R1–R2.

    El dispositivo 2 (24 V, 480 mW) está en paralelo con R1 + R2 y el dispositivo 1 (9 V, 45 mW), con R2. Planteo:
    los dispositivos toman 20 mA y 5 mA. Falta un dato para fijar R1 y R2: se elige que R2 lleve 25 mA (cinco veces
    la corriente del dispositivo 1, para que la tensión dependa poco de la carga); la corriente total, 50 mA, queda
    bajo los 60 mA del fusible.
    """
    i_r2 = 25e-3
    r2 = 9.0 / i_r2
    r1 = (24.0 - 9.0) / (i_r2 + 5e-3)
    v = _nodal(red_2_83(r1, r2), {'F': 24.0 / 2.0})
    return {
        'R1 [Ω]': r1,
        'R2 [Ω]': r2,
        'I fusible [mA]': (24.0 - v['F']) / 2.0 * 1e3,
        'V dispositivo 1 [V]': v['M'],
        'V dispositivo 2 [V]': v['F'],
        'metodo': 'Divisor R1–R2 diseñado sin la caída del fusible; luego se verifica con ella por análisis nodal.',
        'nota': 'Es un diseño posible entre muchos: cualquier corriente de R2 hasta 35 mA respeta el fusible. Los 2 Ω '
        'del fusible bajan las tensiones a unos 23.9 V y 8.96 V, menos de 0.5 % de error.',
    }
