"""Soluciones de los problemas de fin de capítulo del capítulo 5, «Amplificadores operacionales».

Cada función problema_5_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, p, n y o son la entrada no inversora, la inversora y la salida de un amplificador operacional (con un
número si hay varios: p1, n1, o1), «X(+a, −b)» indica la polaridad marcada de una fuente de tensión y «a→b» una
fuente de corriente cuya flecha va del nodo a al nodo b.

Salvo que el problema dé la ganancia A o las resistencias Ri y Ro, el amplificador es ideal: no entra corriente por
sus entradas y, con realimentación negativa, v_p = v_n. Los circuitos se resuelven con _nodal, que escribe la LCK en
cada nodo (análisis nodal en forma matricial) y agrega una ecuación por fuente de tensión y por amplificador: la
restricción v_p = v_n del ideal, o la fuente controlada A·v_d detrás de Ro con Ri entre las entradas del modelo no
ideal. Las respuestas en letras se dan como fórmula y el módulo expone la función numérica que la prueba compara con
ngspice.
"""

import math

import numpy as np

TITULO = 'Amplificadores operacionales'
ARCHIVO = 'cap05-amplificadores-operacionales'
SECCIONES = {
    '5.2': range(1, 8),
    '5.3': range(8, 15),
    '5.4': range(15, 25),
    '5.5': range(25, 37),
    '5.6': range(37, 47),
    '5.7': range(47, 54),
    '5.8': range(54, 75),
    '5.9': range(75, 82),
    '5.10': range(82, 89),
    'Mayor extensión': range(89, 94),
}
PROBLEMAS = range(1, 94)

# Modelo del 741 del ejemplo 5.1: ganancia de lazo abierto, resistencia de entrada y de salida.
A_741, RI_741, RO_741 = 2e5, 2e6, 50.0
# LM324: ngspice no trae el macromodelo; se usa un modelo lineal con su ganancia típica de hoja de datos
# (100 V/mV) y las resistencias del 741.
A_LM324, RI_LM324, RO_LM324 = 1e5, 2e6, 50.0


def _nodos(elementos):
    """Nodos distintos de la referencia, en orden de aparición."""
    nodos = []
    for tipo, *resto in elementos:
        candidatos = resto[:3] if tipo == 'OA' else resto[:2]
        if tipo == 'E':
            candidatos = [*candidatos, *resto[2]]
        for x in candidatos:
            if x != '0' and x not in nodos:
                nodos.append(x)
    return nodos


def _expandir(elementos):
    """Reemplaza cada amplificador no ideal ('AO') por Ri entre las entradas y A·v_d detrás de Ro."""
    salida = []
    for elemento in elementos:
        if elemento[0] == 'AO':
            _, p, n, o, ganancia, ri, ro = elemento
            interno = f'{o}·interno'
            salida += [('R', p, n, ri), ('E', interno, '0', {p: ganancia, n: -ganancia}), ('R', interno, o, ro)]
        else:
            salida.append(elemento)
    return salida


def _nodal(elementos):
    """Tensiones de nodo de un circuito lineal de cd con amplificadores operacionales.

    Cada elemento es una tupla:

    - ('R', a, b, ohm): resistor entre a y b;
    - ('V', a, b, volt): fuente de tensión con v_a − v_b = volt;
    - ('I', a, b, amp): fuente de corriente que sale del nodo a y entra al nodo b;
    - ('E', a, b, {x: g}): fuente de tensión controlada, v_a − v_b = Σ g·v_x;
    - ('OA', p, n, o): amplificador ideal; impone v_p = v_n y entrega por o la corriente que haga falta;
    - ('AO', p, n, o, A, Ri, Ro): amplificador con ganancia A, resistencia de entrada Ri y de salida Ro.

    Se escribe la LCK (corrientes que salen) en cada nodo y una ecuación por fuente de tensión o amplificador ideal.
    Devuelve {nodo: tensión}, con '0' incluido, y {'i(o)': corriente que el amplificador ideal entrega al nodo o}.
    """
    elementos = _expandir(elementos)
    nodos = _nodos(elementos)
    indice = {n: k for k, n in enumerate(nodos)}
    ramas = [e for e in elementos if e[0] in ('V', 'E', 'OA')]
    tam = len(nodos) + len(ramas)
    m = np.zeros((tam, tam))
    z = np.zeros(tam)

    def sumar(fila, col, valor):
        if fila is not None and col is not None:
            m[fila, col] += valor

    fila = len(nodos)
    for tipo, a, b, valor, *_ in elementos:
        ia, ib = indice.get(a), indice.get(b)
        if tipo == 'R':
            for f, c, g in ((ia, ia, 1), (ib, ib, 1), (ia, ib, -1), (ib, ia, -1)):
                sumar(f, c, g / valor)
        elif tipo == 'I':
            if ia is not None:
                z[ia] -= valor
            if ib is not None:
                z[ib] += valor
        elif tipo == 'OA':
            sumar(indice.get(valor), fila, 1.0)  # corriente que sale de o hacia el amplificador
            sumar(fila, ia, 1.0)
            sumar(fila, ib, -1.0)
            fila += 1
        else:  # 'V' o 'E'
            sumar(ia, fila, 1.0)
            sumar(ib, fila, -1.0)
            sumar(fila, ia, 1.0)
            sumar(fila, ib, -1.0)
            if tipo == 'V':
                z[fila] = valor
            else:
                for x, g in valor.items():
                    sumar(fila, indice.get(x), -g)
            fila += 1
    x = np.linalg.solve(m, z)
    v = {'0': 0.0, **{n: float(x[k]) for n, k in indice.items()}}
    for k, (tipo, *resto) in enumerate(ramas):
        if tipo == 'OA':
            v[f'i({resto[2]})'] = -float(x[len(nodos) + k])
    return v


def _ppm(real, ideal):
    """Diferencia relativa, en partes por millón, entre el valor del modelo no ideal y el del ideal."""
    return (real - ideal) / ideal * 1e6


# --- Sección 5.2: amplificadores operacionales ---


def problema_5_1():
    """Figura 5.43: modelo de un amplificador con 1.5 MΩ entre las entradas, 60 Ω de salida y A = 8×10⁴."""
    return {
        'a) Ri [MΩ]': 1.5,
        'b) Ro [Ω]': 60.0,
        'c) A [dB]': 20 * math.log10(8e4),
        'metodo': 'Ri y Ro se leen del modelo; la ganancia en decibeles es 20·log10(A).',
    }


def problema_5_2():
    """Ganancia de lazo abierto 10⁵; 10 µV en la entrada inversora y 20 µV en la no inversora."""
    return {'vo [V]': 1e5 * (20e-6 - 10e-6), 'metodo': 'vo = A(v2 − v1), con v2 la entrada no inversora.'}


def problema_5_3():
    """Ganancia de lazo abierto 2×10⁵; −20 µV en la entrada inversora y 30 µV en la no inversora."""
    return {
        'vo [V]': 2e5 * (30e-6 - (-20e-6)),
        'metodo': 'vo = A(v2 − v1) = 2×10⁵ · 50 µV.',
        'nota': 'Se supone que la alimentación permite 10 V a la salida (el problema no da los rieles).',
    }


def problema_5_4():
    """Salida de −4 V con 1 mV en la entrada no inversora y A = 2×10⁶; se busca la entrada inversora."""
    v1 = 1e-3 - (-4.0) / 2e6
    return {'v1 [mV]': v1 * 1e3, 'metodo': 'De vo = A(v2 − v1): v1 = v2 − vo/A.'}


def problema_5_5():
    """Figura 5.44: seguidor de tensión, vi en la entrada no inversora y la salida unida a la inversora.

    Modelo no ideal: A = 10⁵, Ri = 10 kΩ, Ro = 100 Ω, sin carga.
    """
    v = _nodal([('V', 'p', '0', 1.0), ('AO', 'p', 'o', 'o', 1e5, 1e4, 100.0)])
    return {
        'vo/vi': v['o'],
        'desvío del ideal [ppm]': _ppm(v['o'], 1.0),
        'metodo': 'Modelo con Ri, Ro y A·vd; LCK en la salida (con vi = 1 V): vo/vi = (A + Ro/Ri)/(1 + A + Ro/Ri).',
    }


def problema_5_6():
    """Figura 5.45: entrada no inversora a tierra; una fuente de 1 mV entre la entrada inversora (+) y la salida (−).

    Modelo del 741 del ejemplo 5.1 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω).
    """
    v = _nodal([('V', 'n', 'o', 1e-3), ('AO', '0', 'n', 'o', A_741, RI_741, RO_741)])
    return {
        'vo [mV]': v['o'] * 1e3,
        'desvío del ideal [ppm]': _ppm(v['o'], -1e-3),
        'metodo': 'Modelo del 741: LCK en la entrada inversora y en la salida, con vn = vo + 1 mV.',
        'nota': 'Con el modelo ideal sale vo = −1 mV; A, Ri y Ro lo corrigen en la sexta cifra.',
    }


def problema_5_7():
    """Figura 5.46: inversor con 10 kΩ de entrada y 100 kΩ de realimentación, alimentado con 1 mV.

    Modelo no ideal: A = 10⁵, Ri = 100 kΩ, Ro = 100 Ω. La figura marca vd con + en la entrada inversora.
    """
    v = _nodal([('V', 's', '0', 1e-3), ('R', 's', 'n', 1e4), ('R', 'n', 'o', 1e5),
                ('AO', '0', 'n', 'o', 1e5, 1e5, 100.0)])  # fmt: skip
    return {
        'vd [µV]': v['n'] * 1e6,
        'vd = v2 − v1 [µV]': -v['n'] * 1e6,
        'vo [mV]': v['o'] * 1e3,
        'metodo': 'Modelo con Ri, Ro y A·vd: LCK en la entrada inversora y en la salida.',
        'nota': 'vd se da con la polaridad de la figura (+ en la entrada inversora), opuesta a la del modelo; con la '
        'definición del capítulo, vd = v2 − v1 (no inversora menos inversora), tiene el signo opuesto.',
    }


# --- Sección 5.3: amplificador operacional ideal ---


def problema_5_8():
    """Figura 5.47.

    a) 1 mA entra a la entrada inversora, que se realimenta con 2 kΩ; la no inversora a tierra.
    b) 1 V (+ arriba) en la no inversora; de la inversora sale una fuente de 2 V (+ hacia la entrada) en serie con
    10 kΩ hasta la salida; 2 kΩ de carga.
    """
    a = _nodal([('I', '0', 'n', 1e-3), ('R', 'n', 'o', 2e3), ('OA', '0', 'n', 'o')])
    b = _nodal([('V', 'p', '0', 1.0), ('V', 'n', 't', 2.0), ('R', 't', 'o', 1e4), ('R', 'o', '0', 2e3),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'a) vo [V]': a['o'],
        'b) vo [V]': b['o'],
        'metodo': 'a) vn = 0 y la corriente pasa toda por 2 kΩ; b) vn = 1 V y por 10 kΩ no circula corriente.',
    }


def problema_5_9():
    """Figura 5.48.

    a) 1 mA entra a la entrada inversora, realimentada con 2 kΩ; 4 V en la no inversora.
    b) 3 V en la no inversora; la inversora está 1 V por encima de la salida; 2 kΩ de carga.
    """
    a = _nodal([('I', '0', 'n', 1e-3), ('R', 'n', 'o', 2e3), ('V', 'p', '0', 4.0), ('OA', 'p', 'n', 'o')])
    b = _nodal([('V', 'p', '0', 3.0), ('V', 'n', 'o', 1.0), ('R', 'o', '0', 2e3), ('OA', 'p', 'n', 'o')])
    return {
        'a) vo [V]': a['o'],
        'b) vo [V]': b['o'],
        'metodo': 'vn = vp; a) LCK en la entrada inversora; b) LTK en la fuente de 1 V.',
    }


def problema_5_10():
    """Figura 5.49: vs llega por 20 kΩ a la entrada no inversora; divisor de dos 10 kΩ de la salida a la inversora."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'p', 2e4), ('R', 'o', 'n', 1e4), ('R', 'n', '0', 1e4),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'vo/vs': v['o'], 'metodo': 'No inversor: por 20 kΩ no circula corriente; vo/vs = 1 + 10k/10k.'}


def problema_5_11():
    """Figura 5.50: 3 V alimentan la entrada inversora por 2 kΩ y el divisor 5 kΩ–10 kΩ de la no inversora.

    8 kΩ de la salida a la entrada inversora y 4 kΩ de carga; io es la corriente de salida del amplificador.
    """
    v = _nodal([('V', 's', '0', 3.0), ('R', 's', 'n', 2e3), ('R', 's', 'p', 5e3), ('R', 'p', '0', 1e4),
                ('R', 'n', 'o', 8e3), ('R', 'o', '0', 4e3), ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'io [mA]': v['i(o)'] * 1e3,
        'metodo': 'vp = 2 V por divisor; LCK en n; io = vo/4k + (vo − vn)/8k.',
    }


def problema_5_12():
    """Figura 5.51: vs por 5 kΩ a la entrada inversora, 25 kΩ de realimentación; 10 kΩ de la no inversora a tierra."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n', 5e3), ('R', 'n', 'o', 25e3), ('R', 'p', '0', 1e4),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'vo/vs': v['o'], 'metodo': 'Inversor (por 10 kΩ no circula corriente, vp = 0): −25k/5k.'}


def problema_5_13():
    """Figura 5.52: 1 V sobre el divisor 10 kΩ–90 kΩ, cuyo punto medio va a la entrada no inversora.

    Inversora: 50 kΩ a tierra y 100 kΩ a la salida; 10 kΩ de carga; io sale del amplificador.
    """
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'p', 1e4), ('R', 'p', '0', 9e4), ('R', 'n', '0', 5e4),
                ('R', 'n', 'o', 1e5), ('R', 'o', '0', 1e4), ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'io [mA]': v['i(o)'] * 1e3,
        'metodo': 'vp = 0.9 V; no inversor de ganancia 3; io = vo/10k + (vo − vn)/100k.',
    }


def problema_5_14():
    """Figura 5.53: 2 mA entran al nodo A, que tiene 5 kΩ a tierra, 20 kΩ a la entrada inversora y 10 kΩ a la salida.

    Otro 10 kΩ une la salida con la entrada inversora; la no inversora está a tierra.
    """
    v = _nodal([('I', '0', 'a', 2e-3), ('R', 'a', '0', 5e3), ('R', 'a', 'n', 2e4), ('R', 'a', 'o', 1e4),
                ('R', 'o', 'n', 1e4), ('OA', '0', 'n', 'o')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'metodo': 'vn = 0; LCK en A y en n: vA = 5 V y vo = −vA/2.',
        'nota': 'El cable de la fuente cruza el del 5 kΩ sin el puente que la figura 5.71 usa para los cruces sin '
        'unión: se toma como un nodo.',
    }


# --- Sección 5.4: amplificador inversor ---


def ganancia_5_15(r1, r2, r3):
    """vo/is [Ω] de la figura 5.54: is entra a la entrada inversora, R1 de ahí a T, R2 de T a tierra, R3 de T a o."""
    return -(r1 + r3 + r1 * r3 / r2)


def problema_5_15():
    """Figura 5.54: red en T (R1, R2 a tierra, R3) en la realimentación; is entra a la entrada inversora."""
    return {
        'a) vo/is': '$-\\left(R_1+R_3+\\dfrac{R_1R_3}{R_2}\\right)$',
        'b) vo/is [kΩ]': ganancia_5_15(20e3, 25e3, 40e3) * 1e-3,
        'metodo': 'vn = 0: is pasa por R1, vT = −is·R1; LCK en T da la corriente de R3.',
    }


def problema_5_16():
    """Figura 5.55: 0.5 V por 5 kΩ a la entrada inversora (ix), 10 kΩ de realimentación.

    La salida alimenta el divisor 2 kΩ–8 kΩ cuyo punto medio va a la no inversora; iy es la corriente de salida.
    """
    v = _nodal([('V', 's', '0', 0.5), ('R', 's', 'n', 5e3), ('R', 'n', 'o', 1e4), ('R', 'o', 'p', 2e3),
                ('R', 'p', '0', 8e3), ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'ix [µA]': (0.5 - v['n']) / 5e3 * 1e6,
        'iy [µA]': v['i(o)'] * 1e6,
        'metodo': 'vp = 0.8vo = vn; LCK en n da vo = 1/1.4 V; iy suma las corrientes de 10 kΩ y de 2 kΩ + 8 kΩ.',
    }


def problema_5_17():
    """Figura 5.56: inversor con 5 kΩ de entrada; un conmutador elige la realimentación: 12 kΩ, 80 kΩ o 2 MΩ."""
    ganancias = {}
    for pos, rf in (('a', 12e3), ('b', 80e3), ('c', 2e6)):
        v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n', 5e3), ('R', 'n', 'o', rf), ('R', 'o', '0', 1e4),
                    ('OA', '0', 'n', 'o')])  # fmt: skip
        ganancias[f'{pos}) vo/vi'] = v['o']
    return {**ganancias, 'metodo': 'Inversor: vo/vi = −Rf/5k; la carga de 10 kΩ no influye.'}


def problema_5_18():
    """Figura 5.57: inversor (2 mV, 2 kΩ, 10 kΩ) con 8 kΩ de carga; 12 kΩ de la salida a a; 20 kΩ entre a y b."""
    v = _nodal([('V', 's', '0', 2e-3), ('R', 's', 'n', 2e3), ('R', 'n', 'o', 1e4), ('R', 'o', '0', 8e3),
                ('OA', '0', 'n', 'o')])  # fmt: skip
    vth, rth = v['o'], 12e3
    potencia = (vth / (rth + 20e3)) ** 2 * 20e3
    return {
        'VTh [mV]': vth * 1e3,
        'RTh [kΩ]': rth * 1e-3,
        'p [nW]': potencia * 1e9,
        'metodo': 'La salida ideal es una fuente de −10 mV (el 8 kΩ no cambia nada): VTh = vo, RTh = 12 kΩ.',
    }


def problema_5_19():
    """Figura 5.58: 1 V, 2 kΩ en serie y 4 kΩ a tierra; 4 kΩ al inversor de 10 kΩ; 5 kΩ de carga; io de salida."""
    v = _nodal(circuito_5_19())
    return {
        'io [mA]': v['i(o)'] * 1e3,
        'metodo': 'vn = 0: LCK en el nodo del divisor (vA = 0.5 V), vo = −10k·vA/4k; io = vo/5k + vo/10k.',
    }


def circuito_5_19(opamp=('OA',)):
    """Elementos de la figura 5.58; opamp elige el modelo (ideal o ('AO', A, Ri, Ro))."""
    return [('V', 's', '0', 1.0), ('R', 's', 'a', 2e3), ('R', 'a', '0', 4e3), ('R', 'a', 'n', 4e3),
            ('R', 'n', 'o', 1e4), ('R', 'o', '0', 5e3), (opamp[0], '0', 'n', 'o', *opamp[1:])]  # fmt: skip


def problema_5_20():
    """Figura 5.59: 9 V por 4 kΩ al nodo A; de A, 4 kΩ a la entrada inversora y 8 kΩ a la salida.

    2 kΩ de la salida a la entrada inversora; vs (aquí 0) en la no inversora.
    """
    v = _nodal([('V', 's', '0', 9.0), ('R', 's', 'a', 4e3), ('R', 'a', 'n', 4e3), ('R', 'a', 'o', 8e3),
                ('R', 'o', 'n', 2e3), ('V', 'p', '0', 0.0), ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'vo [V]': v['o'], 'metodo': 'vn = 0; LCK en n (vo = −vA/2) y en A: 5.5vA = 18.'}


def problema_5_21():
    """Figura 5.60: 3 V por 4 kΩ a la entrada inversora, 10 kΩ de realimentación y 1 V en la no inversora."""
    v = _nodal([('V', 's', '0', 3.0), ('R', 's', 'n', 4e3), ('R', 'n', 'o', 1e4), ('V', 'p', '0', 1.0),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'vo [V]': v['o'], 'metodo': 'vn = 1 V; LCK en n: (3 − 1)/4k = (1 − vo)/10k.'}


def problema_5_22():
    """Diseño de un inversor de ganancia −15."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n', 10e3), ('R', 'n', 'o', 150e3), ('OA', '0', 'n', 'o')])
    return {
        'R1 [kΩ]': 10.0,
        'Rf [kΩ]': 150.0,
        'vo/vs': v['o'],
        'metodo': 'Inversor: −Rf/R1 = −15; se elige R1 = 10 kΩ y Rf = 150 kΩ.',
        'nota': 'Cualquier par con Rf = 15R1 sirve.',
    }


def ganancia_5_23(r1, r2, rf):
    """vo/vs de la figura 5.61 (r2 queda entre la entrada inversora y tierra)."""
    del r2  # entre dos puntos a 0 V: no lleva corriente
    return -rf / r1


def problema_5_23():
    """Figura 5.61: inversor con R1 y Rf; además R2 de la entrada inversora a tierra."""
    return {
        'vo/vs': '$-\\dfrac{R_f}{R_1}$',
        'metodo': 'vn = vp = 0: R2 queda con 0 V en sus bornes y no influye; la corriente de R1 pasa por Rf.',
    }


def ganancia_5_24(r1, r2, r3, r4, rf):
    """Constante k = vo/vs de la figura 5.62."""
    return r3 / (r3 + r4) * (1 + rf / r1 + rf / r2) - rf / r2


def problema_5_24():
    """Figura 5.62: puente R1–R2 (arriba) y R3–R4 (abajo) excitado por vs entre sus vértices izquierdo y derecho.

    El vértice izquierdo es tierra; el superior va a la entrada inversora (Rf a la salida); el inferior a la no
    inversora.
    """
    return {
        'k': '$\\dfrac{R_3}{R_3+R_4}\\left(1+\\dfrac{R_f}{R_1}+\\dfrac{R_f}{R_2}\\right)-\\dfrac{R_f}{R_2}$',
        'metodo': 'vp = vs·R3/(R3 + R4) por divisor (no entra corriente); LCK en el vértice superior con vn = vp.',
    }


# --- Sección 5.5: amplificador no inversor ---


def problema_5_25():
    """Figura 5.63: seguidor de 2 V que alimenta 12 kΩ en serie con 20 kΩ; vo sobre el de 20 kΩ."""
    v = _nodal([('V', 'p', '0', 2.0), ('OA', 'p', 'o', 'o'), ('R', 'o', 'x', 12e3), ('R', 'x', '0', 20e3)])
    return {'vo [V]': v['x'], 'metodo': 'El seguidor fija 2 V en su salida; divisor 20/(12 + 20).'}


def problema_5_26():
    """Figura 5.64: no inversor con 0.4 V en la entrada, 8 kΩ a tierra y 2 kΩ de realimentación; 5 kΩ de carga."""
    v = _nodal([('V', 'p', '0', 0.4), ('R', 'n', '0', 8e3), ('R', 'n', 'o', 2e3), ('R', 'o', '0', 5e3),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'io [mA]': v['o'] / 5e3 * 1e3, 'metodo': 'No inversor: vo = 0.4(1 + 2/8) = 0.5 V; io = vo/5k.'}


def problema_5_27():
    """Figura 5.65: 5 V con 16 Ω en serie sobre 24 Ω; seguidor de esa tensión; 8 Ω y 12 Ω en serie a la salida."""
    v = _nodal([('V', 's', '0', 5.0), ('R', 's', 'p', 16.0), ('R', 'p', '0', 24.0), ('OA', 'p', 'o', 'o'),
                ('R', 'o', 'x', 8.0), ('R', 'x', '0', 12.0)])  # fmt: skip
    return {'vo [V]': v['x'], 'metodo': 'Divisor a la entrada (v1 = 3 V), seguidor (v2 = v1) y divisor 12/(8 + 12).'}


def problema_5_28():
    """Figura 5.66: no inversor con 0.4 V, 10 kΩ a tierra y 50 kΩ de realimentación; 20 kΩ de carga (io)."""
    v = _nodal([('V', 'p', '0', 0.4), ('R', 'n', '0', 1e4), ('R', 'n', 'o', 5e4), ('R', 'o', '0', 2e4),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {'io [mA]': v['o'] / 2e4 * 1e3, 'metodo': 'vo = 0.4(1 + 50/10) = 2.4 V; io = vo/20k.'}


def ganancia_5_29(r1, r2):
    """vo/vi de la figura 5.67."""
    return r2 / (r1 + r2) * (1 + r2 / r1)


def problema_5_29():
    """Figura 5.67: divisor R1–R2 a la entrada no inversora y la misma pareja (R1 a tierra, R2 a la salida) atrás."""
    return {
        'vo/vi': '$\\dfrac{R_2}{R_1}$',
        'metodo': 'vp = vi·R2/(R1 + R2) y vo = vp(1 + R2/R1); el producto se simplifica a R2/R1.',
    }


def problema_5_30():
    """Figura 5.68: seguidor de 1.2 V; 60 kΩ hasta un nodo con 30 kΩ y 20 kΩ (ix) en paralelo a tierra."""
    v = _nodal([('V', 'p', '0', 1.2), ('OA', 'p', 'o', 'o'), ('R', 'o', 'x', 6e4), ('R', 'x', '0', 3e4),
                ('R', 'x', '0', 2e4)])  # fmt: skip
    return {
        'ix [µA]': v['x'] / 2e4 * 1e6,
        'p [µW]': v['x'] ** 2 / 2e4 * 1e6,
        'metodo': 'Seguidor: 1.2 V sobre 60k en serie con 30k∥20k = 12k; vx = 0.2 V.',
    }


def problema_5_31():
    """Figura 5.69: 4 mA entran al nodo A (3 kΩ a tierra); 6 kΩ de A al nodo B (6 kΩ a tierra, ix).

    B va a un seguidor cuya salida vuelve a A por 12 kΩ.
    """
    v = _nodal([('I', '0', 'a', 4e-3), ('R', 'a', '0', 3e3), ('R', 'a', 'b', 6e3), ('R', 'b', '0', 6e3),
                ('OA', 'b', 'o', 'o'), ('R', 'a', 'o', 12e3)])  # fmt: skip
    return {
        'ix [mA]': v['b'] / 6e3 * 1e3,
        'metodo': 'Seguidor: vo = vB = vA/2; LCK en A: 4 mA = vA(1/3k + 1/12k + 1/24k).',
        'nota': 'El cruce de la fuente con la bajada del 3 kΩ se toma como un nodo (como en 5.14).',
    }


def problema_5_32():
    """Figura 5.70: no inversor (4 mV, 10 kΩ a tierra, 50 kΩ) que alimenta 20 kΩ (ix) y luego 60 kΩ ∥ 30 kΩ."""
    v = _nodal([('V', 'p', '0', 4e-3), ('R', 'n', '0', 1e4), ('R', 'n', 'o', 5e4), ('R', 'o', 'x', 2e4),
                ('R', 'x', '0', 6e4), ('R', 'x', '0', 3e4), ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'ix [µA]': (v['o'] - v['x']) / 2e4 * 1e6,
        'vo [mV]': v['x'] * 1e3,
        'p [nW]': v['x'] ** 2 / 6e4 * 1e9,
        'metodo': 'Salida del amplificador 24 mV; divisor 20k/(20k + 60k∥30k) = 1/2.',
    }


def problema_5_33():
    """Figura 5.71: 1 mA sobre 4 kΩ en la entrada no inversora; inversora con 2 kΩ a tierra y 1 kΩ a la salida.

    3 kΩ de carga; ix es la corriente del 1 kΩ hacia el nodo de salida.
    """
    v = _nodal([('I', '0', 'a', 1e-3), ('R', 'a', '0', 4e3), ('R', 'n', '0', 2e3), ('R', 'n', 'o', 1e3),
                ('R', 'o', '0', 3e3), ('OA', 'a', 'n', 'o')])  # fmt: skip
    return {
        'ix [mA]': (v['n'] - v['o']) / 1e3 * 1e3,
        'p [mW]': v['o'] ** 2 / 3e3 * 1e3,
        'metodo': 'vp = 4 V; no inversor de ganancia 1.5: vo = 6 V; ix = (vn − vo)/1k.',
        'nota': 'ix negativa: la corriente del 1 kΩ va de la salida hacia la entrada inversora.',
    }


def ganancia_5_34(r1, r2, r3, r4):
    """Coeficientes (de v1, de v2) de vo en la figura 5.72."""
    k = (1 + r4 / r3) / (r1 + r2)
    return k * r2, k * r1


def problema_5_34():
    """Figura 5.72: v1 y v2 llegan por R1 y R2 a la entrada no inversora; no inversor con R3 a tierra y R4."""
    return {
        'vo': '$\\left(1+\\dfrac{R_4}{R_3}\\right)\\dfrac{R_2v_1+R_1v_2}{R_1+R_2}$',
        'metodo': 'Millman en la entrada no inversora (no entra corriente) y ganancia del no inversor.',
    }


def problema_5_35():
    """Diseño de un no inversor de ganancia 10."""
    v = _nodal([('V', 'p', '0', 1.0), ('R', 'n', '0', 10e3), ('R', 'n', 'o', 90e3), ('OA', 'p', 'n', 'o')])
    return {
        'R1 [kΩ]': 10.0,
        'Rf [kΩ]': 90.0,
        'vo/vi': v['o'],
        'metodo': 'No inversor: 1 + Rf/R1 = 10; R1 = 10 kΩ a tierra y Rf = 90 kΩ de la salida a la entrada inversora.',
        'nota': 'Cualquier par con Rf = 9R1 sirve.',
    }


def problema_5_36():
    """Figura 5.73: no inversor con vs en la entrada, R1 a tierra y R2 de realimentación; a es la salida, b tierra."""
    return {
        'VTh': '$\\left(1+\\dfrac{R_2}{R_1}\\right)v_s$',
        'RTh [Ω]': 0.0,
        'metodo': 'VTh es la salida en vacío; con una fuente io en a-b la salida ideal no cambia: RTh = 0.',
    }


# --- Sección 5.6: amplificador sumador ---


def _sumador(entradas, rf):
    """Salida de un sumador inversor: entradas = [(tensión, resistor)], rf la realimentación."""
    elementos = [('R', 'n', 'o', rf), ('OA', '0', 'n', 'o')]
    for k, (tension, r) in enumerate(entradas):
        elementos += [('V', f's{k}', '0', tension), ('R', f's{k}', 'n', r)]
    return _nodal(elementos)['o']


def problema_5_37():
    """Figura 5.74: sumador inversor con 30 kΩ; entran +1 V por 10 kΩ, +2 V por 20 kΩ y −3 V por 30 kΩ."""
    return {
        'vo [V]': _sumador([(1.0, 1e4), (2.0, 2e4), (-3.0, 3e4)], 3e4),
        'metodo': 'vo = −30k(1/10k + 2/20k − 3/30k); la fuente de 3 V tiene el + del lado de tierra.',
    }


def problema_5_38():
    """Figura 5.75: sumador inversor con 50 kΩ; +10 mV/25 kΩ, −20 mV/20 kΩ, +50 mV/10 kΩ y −100 mV/50 kΩ."""
    vo = _sumador([(10e-3, 25e3), (-20e-3, 20e3), (50e-3, 1e4), (-100e-3, 5e4)], 5e4)
    return {
        'vo [mV]': vo * 1e3,
        'metodo': 'vo = −50k·Σ vk/Rk, con el signo de cada fuente según su polaridad.',
    }


def problema_5_39():
    """Figura 5.76: sumador inversor con 50 kΩ; +2 V por 10 kΩ, v2 por 20 kΩ y −1 V por 50 kΩ; vo = −16.5 V."""
    v2 = (16.5 - 5 * 2.0 - 1 * (-1.0)) / 2.5
    return {'v2 [V]': v2, 'metodo': 'vo = −(5·2 + 2.5v2 − 1) = −16.5 → v2.'}


def ganancia_5_40(r, r1, r2):
    """Coeficiente común de v1, v2 y v3 en vo de la figura 5.77."""
    del r  # las tres R son iguales y se cancelan
    return (1 + r1 / r2) / 3


def problema_5_40():
    """Figura 5.77: v1, v2 y v3, cada una con un R en serie, llegan a la entrada no inversora; divisor R1–R2 atrás."""
    return {
        'vo': '$\\left(1+\\dfrac{R_1}{R_2}\\right)\\dfrac{v_1+v_2+v_3}{3}$',
        'metodo': 'Millman en la entrada no inversora: vp es el promedio; no inversor con R1 arriba y R2 abajo.',
    }


def problema_5_41():
    """Diseño de un promediador de cuatro entradas con 10 kΩ de realimentación."""
    vo = _sumador([(1.0, 4e4), (2.0, 4e4), (3.0, 4e4), (4.0, 4e4)], 1e4)
    return {
        'R entrada [kΩ]': 40.0,
        'Rf [kΩ]': 10.0,
        'vo con 1, 2, 3, 4 V [V]': vo,
        'metodo': 'Sumador inversor con Rf/Ri = 1/4: cuatro entradas de 40 kΩ.',
    }


def problema_5_42():
    """Sumador de tres entradas de 30 kΩ convertido en promediador."""
    return {'Rf [kΩ]': 30.0 / 3, 'metodo': 'Rf/R = 1/3.'}


def problema_5_43():
    """Sumador de cuatro entradas de 12 kΩ convertido en promediador."""
    return {'Rf [kΩ]': 12.0 / 4, 'metodo': 'Rf/R = 1/4.'}


def ganancia_5_44(r1, r2, r3, r4):
    """Coeficientes (de v1, de v2) de la fórmula a demostrar en la figura 5.78."""
    k = (r3 + r4) / (r3 * (r1 + r2))
    return k * r2, k * r1


def problema_5_44():
    """Figura 5.78: R3 de la entrada inversora a tierra y R4 a la salida; v1 y v2 por R1 y R2 a la no inversora."""
    return {
        'vo': '$\\dfrac{R_3+R_4}{R_3(R_1+R_2)}(R_2v_1+R_1v_2)$',
        'metodo': 'vp = (R2v1 + R1v2)/(R1 + R2) (Millman, no entra corriente); vo = (1 + R4/R3)vp.',
    }


def problema_5_45():
    """Diseño de vo = 3v1 − 2v2 con resistores de hasta 100 kΩ."""
    v = _nodal([('V', 'p', '0', 1.0), ('V', 's2', '0', 1.0), ('R', 's2', 'n', 10e3), ('R', 'n', 'o', 20e3),
                ('OA', 'p', 'n', 'o')])  # fmt: skip
    return {
        'circuito': 'v1 directo a la entrada no inversora; v2 por 10 kΩ a la inversora; 20 kΩ de realimentación',
        'vo con v1 = v2 = 1 V [V]': v['o'],
        'metodo': 'vo = (1 + 20/10)v1 − (20/10)v2 = 3v1 − 2v2.',
        'nota': 'Hay otros diseños válidos (por ejemplo, un sumador de dos etapas).',
    }


def problema_5_46():
    """Diseño con dos amplificadores de −vo = (v1 − v2)/3 + v3/2."""
    return {
        'etapa 1': 'inversor de v2 con 10 kΩ y 10 kΩ: va = −v2',
        'etapa 2': 'sumador inversor con Rf = 10 kΩ; v1 por 30 kΩ, va por 30 kΩ y v3 por 20 kΩ',
        'metodo': 'vo = −(v1/3 + va/3 + v3/2) = −[(v1 − v2)/3 + v3/2].',
        'nota': 'Diseño posible, comprobado en la prueba; hay otros.',
    }


def circuito_5_46(v1, v2, v3):
    """Elementos del diseño del problema 5.46."""
    return [('V', 'x1', '0', v1), ('V', 'x2', '0', v2), ('V', 'x3', '0', v3),
            ('R', 'x2', 'n1', 1e4), ('R', 'n1', 'o1', 1e4), ('OA', '0', 'n1', 'o1'),
            ('R', 'x1', 'n2', 3e4), ('R', 'o1', 'n2', 3e4), ('R', 'x3', 'n2', 2e4), ('R', 'n2', 'o', 1e4),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


# --- Sección 5.7: amplificador diferencial ---


def _diferencial(v1, v2, r1, r2, r3, r4):
    """Amplificador de diferencia: v1 por r1 a la entrada inversora (r2 a la salida), v2 por r3 a la no inversora
    (r4 a tierra). Devuelve las tensiones de nodo; las fuentes se llaman a (v1) y b (v2).
    """  # noqa: D205
    return _nodal([('V', 'a', '0', v1), ('R', 'a', 'n', r1), ('R', 'n', 'o', r2), ('V', 'b', '0', v2),
                   ('R', 'b', 'p', r3), ('R', 'p', '0', r4), ('OA', 'p', 'n', 'o')])  # fmt: skip


def problema_5_47():
    """Figura 5.79: v1 = 1 V por 2 kΩ a la entrada inversora (30 kΩ a la salida); v2 = 2 V al divisor 2 kΩ–20 kΩ."""
    v = _diferencial(1.0, 2.0, 2e3, 3e4, 2e3, 2e4)
    return {'vo [V]': v['o'], 'metodo': 'vp = 2·20/22 V; vo = (1 + 30/2)vp − (30/2)v1.'}


def circuito_5_48(opamp=('OA',)):
    """Elementos de la figura 5.80; opamp elige el modelo (ideal o ('AO', A, Ri, Ro))."""
    return [('V', 'l', '0', 5e-3), ('R', 'l', 't', 1e4), ('R', 't', '0', 3e4), ('R', 'l', 'b', 4e4),
            ('R', 'b', '0', 6e4), ('R', 't', 'n', 2e4), ('R', 'n', 'o', 8e4), ('R', 'b', 'p', 2e4),
            ('R', 'p', '0', 8e4), (opamp[0], 'p', 'n', 'o', *opamp[1:])]  # fmt: skip


def problema_5_48():
    """Figura 5.80: puente (10 kΩ y 30 kΩ arriba, 40 kΩ y 60 kΩ abajo) excitado con 5 mV; su otro vértice a tierra.

    Los vértices superior e inferior alimentan, por 20 kΩ cada uno, un amplificador de diferencia con 80 kΩ.
    """
    v = _nodal(circuito_5_48())
    return {
        'vo [mV]': v['o'] * 1e3,
        'metodo': 'Análisis nodal del conjunto: los 20 kΩ cargan el puente, así que no valen sus tensiones en vacío.',
    }


def problema_5_49():
    """Diseño de un amplificador de diferencia de ganancia 2 con 10 kΩ de resistencia de entrada en modo común."""
    r1, r2 = 10e3 / 3, 20e3 / 3
    v = _diferencial(1.0, 1.0, r1, r2, r1, r2)
    r1_otra = 10e3
    return {
        'R1 = R3 [kΩ]': r1 * 1e-3,
        'R2 = R4 [kΩ]': r2 * 1e-3,
        'Rent en modo común [kΩ]': 1.0 / ((1.0 - v['n']) / r1) * 1e-3,
        'con R1 = 10 kΩ: R1 = R3 [kΩ]': r1_otra * 1e-3,
        'con R1 = 10 kΩ: R2 = R4 [kΩ]': 2 * r1_otra * 1e-3,
        'metodo': 'Ganancia R2/R1 = 2; con v1 = v2 cada entrada ve R1 + R2 = 10 kΩ.',
        'nota': 'Se toma la resistencia que ve cada fuente cuando las dos entradas valen lo mismo. Si se lee como la '
        'resistencia R1 de cada entrada, R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ, con la misma ganancia.',
    }


def problema_5_50():
    """Diseño de un circuito que entregue el doble de la diferencia de dos entradas."""
    return {
        'a)': 'amplificador de diferencia con R1 = R3 = 10 kΩ y R2 = R4 = 20 kΩ',
        'b)': 'inversor de v2 (10 kΩ, 10 kΩ) y sumador inversor con v1 y −v2 por 10 kΩ y Rf = 20 kΩ',
        'metodo': 'a) vo = (R2/R1)(v2 − v1); b) vo = −2(v1 − v2) = 2(v2 − v1).',
        'nota': 'Diseño posible, comprobado en la prueba; hay otros.',
    }


def circuito_5_50b(v1, v2):
    """Elementos del diseño de dos amplificadores del problema 5.50 b)."""
    return [('V', 'x1', '0', v1), ('V', 'x2', '0', v2), ('R', 'x2', 'n1', 1e4), ('R', 'n1', 'o1', 1e4),
            ('OA', '0', 'n1', 'o1'), ('R', 'o1', 'n2', 1e4), ('R', 'x1', 'n2', 1e4), ('R', 'n2', 'o', 2e4),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


def problema_5_51():
    """Diseño de un restador con dos amplificadores."""
    return {
        'etapa 1': 'inversor de v1 con 10 kΩ y 10 kΩ: va = −v1',
        'etapa 2': 'sumador inversor con va y v2 por 10 kΩ y Rf = 10 kΩ',
        'metodo': 'vo = −(va + v2) = v1 − v2.',
        'nota': 'Diseño posible, comprobado en la prueba; hay otros.',
    }


def circuito_5_51(v1, v2):
    """Elementos del restador del problema 5.51."""
    return [('V', 'x1', '0', v1), ('V', 'x2', '0', v2), ('R', 'x1', 'n1', 1e4), ('R', 'n1', 'o1', 1e4),
            ('OA', '0', 'n1', 'o1'), ('R', 'o1', 'n2', 1e4), ('R', 'x2', 'n2', 1e4), ('R', 'n2', 'o', 1e4),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


def problema_5_52():
    """Diseño de vo = 2v1 + 4v2 − 5v3 − v4 con resistores de 5 Ω a 100 Ω."""
    return {
        'etapa 1': 'sumador inversor con Rf = 40 Ω; v1 por 20 Ω y v2 por 10 Ω: va = −(2v1 + 4v2)',
        'etapa 2': 'sumador inversor con Rf = 50 Ω; va por 50 Ω, v3 por 10 Ω y v4 por 50 Ω',
        'metodo': 'vo = −(va + 5v3 + v4) = 2v1 + 4v2 − 5v3 − v4.',
        'nota': 'Diseño posible, comprobado en la prueba; hay otros.',
    }


def circuito_5_52(v1, v2, v3, v4):
    """Elementos del diseño del problema 5.52."""
    return [('V', 'x1', '0', v1), ('V', 'x2', '0', v2), ('V', 'x3', '0', v3), ('V', 'x4', '0', v4),
            ('R', 'x1', 'n1', 20.0), ('R', 'x2', 'n1', 10.0), ('R', 'n1', 'o1', 40.0), ('OA', '0', 'n1', 'o1'),
            ('R', 'o1', 'n2', 50.0), ('R', 'x3', 'n2', 10.0), ('R', 'x4', 'n2', 50.0), ('R', 'n2', 'o', 50.0),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


def circuito_5_53(caso, r1, r2, rg):
    """Elementos de la figura 5.81 a), b) o c) con vi = 1 V con la polaridad de la figura (t arriba, b abajo)."""
    if caso == 'a':
        red = [('R', 't', 'n', r1), ('R', 'n', 'o', r2), ('R', 'b', 'p', r1), ('R', 'p', '0', r2)]
    elif caso == 'b':
        red = [('R', 't', 'x', r1 / 2), ('R', 'x', 'n', r1 / 2), ('R', 'b', 'y', r1 / 2), ('R', 'y', 'p', r1 / 2),
               ('R', 'x', 'y', rg), ('R', 'n', 'o', r2), ('R', 'p', '0', r2)]  # fmt: skip
    else:
        red = [('R', 't', 'n', r1), ('R', 'b', 'p', r1), ('R', 'n', 'u', r2 / 2), ('R', 'u', 'o', r2 / 2),
               ('R', 'u', 'w', rg), ('R', 'p', 'w', r2 / 2), ('R', 'w', '0', r2 / 2)]  # fmt: skip
    fuente = ('V', 't', 'b', 1.0) if caso == 'c' else ('V', 'b', 't', 1.0)
    return [fuente, ('V', 't', '0', 0.0) if caso != 'c' else ('V', 'b', '0', 0.0), *red, ('OA', 'p', 'n', 'o')]


def problema_5_53():
    """Figura 5.81: tres amplificadores de diferencia.

    a) el básico, con R1 en cada entrada y R2 en la realimentación y a tierra; b) cada R1 partida en dos mitades,
    con RG entre los puntos medios; c) R1 en cada entrada y cada R2 partida en dos mitades, con RG entre los puntos
    medios de las dos mitades.
    """
    return {
        'a) vo/vi': '$\\dfrac{R_2}{R_1}$',
        'b) vo/vi': '$\\dfrac{R_2}{R_1}\\,\\dfrac{1}{1+R_1/(2R_G)}$',
        'c) vo/vi': '$-\\dfrac{R_2}{R_1}\\left(1+\\dfrac{R_2}{2R_G}\\right)$',
        'metodo': 'a) diferencia con vn = vp; b) Thevenin de cada mitad de entrada con RG/2 al punto medio '
        '(simetría); c) LCK en los puntos medios de R2 y en las entradas.',
        'nota': 'En c) la figura pone el + de vi en la entrada que va a la entrada inversora, por eso sale el signo '
        'menos; con vi medida al revés (como en a y b) vale la expresión positiva.',
    }


# --- Sección 5.8: circuitos del amplificador operacional en cascada ---


def problema_5_54():
    """Figura 5.82: primer inversor con R de entrada y R de realimentación; un R más va desde la salida final.

    Su salida va a un no inversor con R a tierra y R de realimentación (ganancia 2). R = 10 kΩ.
    """
    r = 1e4
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n1', r), ('R', 'n1', 'o1', r), ('R', 'n1', 'o', r),
                ('OA', '0', 'n1', 'o1'), ('R', 'n2', '0', r), ('R', 'n2', 'o', r),
                ('OA', 'o1', 'n2', 'o')])  # fmt: skip
    return {'vo/vs': v['o'], 'metodo': 'vo = 2vo1 y LCK en n1: vs + vo1 + vo = 0 (todas por R).'}


def problema_5_55():
    """Tres etapas con 42 dB en total; las dos primeras iguales y la tercera con un cuarto de esa ganancia."""
    g = (4 * 10 ** (42 / 20)) ** (1 / 3)
    return {
        'A1 = A2': g,
        'A3': g / 4,
        'A1 = A2 [dB]': 20 * math.log10(g),
        'A3 [dB]': 20 * math.log10(g / 4),
        'metodo': 'A³/4 = 10^(42/20).',
    }


def problema_5_56():
    """Figura 5.83: inversor (1 kΩ, 10 kΩ) seguido de otro inversor (20 kΩ, 40 kΩ)."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n1', 1e3), ('R', 'n1', 'o1', 1e4), ('OA', '0', 'n1', 'o1'),
                ('R', 'o1', 'n2', 2e4), ('R', 'n2', 'o', 4e4), ('OA', '0', 'n2', 'o')])  # fmt: skip
    return {'vo/vi': v['o'], 'metodo': 'Producto de las ganancias: (−10)(−2).'}


def problema_5_57():
    """Figura 5.84: inversor de vs1 (25 kΩ, 50 kΩ); sumador inversor (100 kΩ) de esa salida y de vs2 por 50 kΩ.

    Al final, un no inversor con 50 kΩ a tierra y 100 kΩ de realimentación.
    """
    return {
        'vo': '$6v_{s1}-6v_{s2}$',
        'metodo': 'vo1 = −2vs1; vo2 = −(vo1 + 2vs2); vo = 3vo2.',
    }


def circuito_5_57(vs1, vs2):
    """Elementos de la figura 5.84."""
    return [('V', 'a', '0', vs1), ('R', 'a', 'n1', 25e3), ('R', 'n1', 'o1', 5e4), ('OA', '0', 'n1', 'o1'),
            ('R', 'o1', 'n2', 1e5), ('V', 'b', '0', vs2), ('R', 'b', 'n2', 5e4), ('R', 'n2', 'o2', 1e5),
            ('OA', '0', 'n2', 'o2'), ('R', 'n3', '0', 5e4), ('R', 'n3', 'o', 1e5),
            ('OA', 'o2', 'n3', 'o')]  # fmt: skip


def problema_5_58():
    """Figura 5.85: 0.6 V por 1 kΩ al nodo A (3 kΩ a tierra), que va a un seguidor.

    Un inversor suma la salida del seguidor por 2 kΩ y el nodo A por 5 kΩ, con 10 kΩ de realimentación y 4 kΩ de
    carga; io sube por el 4 kΩ.
    """
    v = _nodal([('V', 's', '0', 0.6), ('R', 's', 'a', 1e3), ('R', 'a', '0', 3e3), ('OA', 'a', 'o1', 'o1'),
                ('R', 'o1', 'n2', 2e3), ('R', 'a', 'n2', 5e3), ('R', 'n2', 'o', 1e4), ('R', 'o', '0', 4e3),
                ('OA', '0', 'n2', 'o')])  # fmt: skip
    return {
        'io [mA]': -v['o'] / 4e3 * 1e3,
        'metodo': 'El 5 kΩ carga el nodo A: LCK en A (vA = 0.6/1.533 V); vo = −10k(vA/2k + vA/5k); io = −vo/4k.',
    }


def problema_5_59():
    """Figura 5.86: no inversor de vs (R a tierra, 2R) seguido de un inversor (R, 4R); R = 10 kΩ."""
    r = 1e4
    v = _nodal([('V', 'p', '0', 1.0), ('R', 'n1', '0', r), ('R', 'n1', 'o1', 2 * r), ('OA', 'p', 'n1', 'o1'),
                ('R', 'o1', 'n2', r), ('R', 'n2', 'o', 4 * r), ('OA', '0', 'n2', 'o')])  # fmt: skip
    return {'vo/vs': v['o'], 'metodo': 'Producto de las ganancias: 3 · (−4).'}


def problema_5_60():
    """Figura 5.87: inversor con 5 kΩ y 10 kΩ, seguido de un no inversor (10 kΩ, 2 kΩ) que vuelve por 4 kΩ."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 's', 'n1', 5e3), ('R', 'n1', 'o1', 1e4), ('R', 'n1', 'o', 4e3),
                ('OA', '0', 'n1', 'o1'), ('R', 'n2', '0', 1e4), ('R', 'n2', 'o', 2e3),
                ('OA', 'o1', 'n2', 'o')])  # fmt: skip
    return {'vo/vi': v['o'], 'metodo': 'vo = 1.2vo1 y LCK en n1: vi/5k + vo1/10k + vo/4k = 0.'}


def problema_5_61():
    """Figura 5.88: inversor de 0.4 V (10 kΩ, 20 kΩ) y sumador (40 kΩ) de su salida por 20 kΩ y de −0.2 V por 10 kΩ."""
    v = _nodal(circuito_5_61())
    return {'vo [V]': v['o'], 'metodo': 'vo1 = −0.8 V; vo = −40k(vo1/20k − 0.2/10k).'}


def circuito_5_61():
    """Elementos de la figura 5.88."""
    return [('V', 'a', '0', 0.4), ('R', 'a', 'n1', 1e4), ('R', 'n1', 'o1', 2e4), ('OA', '0', 'n1', 'o1'),
            ('R', 'o1', 'n2', 2e4), ('V', 'b', '0', -0.2), ('R', 'b', 'n2', 1e4), ('R', 'n2', 'o', 4e4),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


def ganancia_5_62(r1, r2, r3, r4, rf):
    """vo/vi de la figura 5.89."""
    return -r2 * r4 * rf / (r1 * ((r3 + r4) * rf + r2 * r4))


def problema_5_62():
    """Figura 5.89: inversor (R1, R2) cuya salida pasa por el divisor R3–R4 a un seguidor; Rf vuelve a la entrada."""
    return {
        'vo/vi': '$-\\dfrac{R_2R_4R_f}{R_1\\left[(R_3+R_4)R_f+R_2R_4\\right]}$',
        'metodo': 'vo = vo1·R4/(R3 + R4); LCK en n1: vi/R1 + vo1/R2 + vo/Rf = 0.',
    }


def ganancia_5_63(r1, r2, r3, r4, r5, r6):
    """vo/vi de la figura 5.90."""
    return r3 * r4 * (r2 * r6 - r1 * r5) / (r1 * r6 * (r3 * r5 - r2 * r4))


def problema_5_63():
    """Figura 5.90: vi entra por R1 al primer inversor (R2, y R3 desde la salida final) y por R6 al segundo.

    El segundo inversor recibe además la salida del primero por R5 y tiene R4 de realimentación.
    """
    return {
        'vo/vi': '$\\dfrac{R_3R_4(R_2R_6-R_1R_5)}{R_1R_6(R_3R_5-R_2R_4)}$',
        'metodo': 'LCK en las entradas inversoras (a 0 V): vi/R1 + vo1/R2 + vo/R3 = 0 y vo1/R5 + vi/R6 + vo/R4 = 0.',
    }


def ganancia_5_64(g1, g2, g3, g4, g):
    """vo/vs de la figura 5.91 (conductancias)."""
    del g  # las dos G se cancelan al restar las ecuaciones
    return (g1 - g2) / (g3 - g4)


def problema_5_64():
    """Figura 5.91: vs entra por G1 al primer inversor (G y G4 desde la salida final) y por G2 al segundo.

    El segundo recibe la salida del primero por G y tiene G3 de realimentación.
    """
    return {
        'vo/vs': '$\\dfrac{G_1-G_2}{G_3-G_4}$',
        'metodo': 'LCK en las entradas inversoras: G1vs + Gvo1 + G4vo = 0 y Gvo1 + G2vs + G3vo = 0; se restan.',
    }


def problema_5_65():
    """Figura 5.92: seguidor de 6 mV, inversor (10 kΩ, 30 kΩ) y no inversor (40 kΩ a tierra, 8 kΩ)."""
    v = _nodal([('V', 's', '0', 6e-3), ('R', 's', 'p1', 5e4), ('OA', 'p1', 'o1', 'o1'), ('R', 'o1', 'n2', 1e4),
                ('R', 'n2', 'o2', 3e4), ('OA', '0', 'n2', 'o2'), ('R', 'o2', 'p3', 2e4), ('R', 'n3', '0', 4e4),
                ('R', 'n3', 'o', 8e3), ('OA', 'p3', 'n3', 'o')])  # fmt: skip
    return {'vo [mV]': v['o'] * 1e3, 'metodo': 'Producto de ganancias: 1 · (−3) · 1.2.'}


def problema_5_66():
    """Figura 5.93: inversor de 4 V (20 kΩ, 40 kΩ) y sumador (100 kΩ) de 6 V/25 kΩ, esa salida/20 kΩ y 2 V/10 kΩ."""
    v = _nodal([('V', 'c', '0', 4.0), ('R', 'c', 'n1', 2e4), ('R', 'n1', 'o1', 4e4), ('OA', '0', 'n1', 'o1'),
                ('V', 'a', '0', 6.0), ('R', 'a', 'n2', 25e3), ('R', 'o1', 'n2', 2e4), ('V', 'b', '0', 2.0),
                ('R', 'b', 'n2', 1e4), ('R', 'n2', 'o', 1e5), ('OA', '0', 'n2', 'o')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'metodo': 'vo1 = −8 V; vo = −100k(6/25k − 8/20k + 2/10k).',
        'nota': 'El cable del 25 kΩ cruza la entrada del sumador sin puente: se toma como un nodo.',
    }


def problema_5_67():
    """Figura 5.94: seguidores de 0.4 V y 0.2 V; inversor (20 kΩ, 80 kΩ) del primero y sumador (80 kΩ) final.

    El sumador recibe la salida del inversor por 40 kΩ y la del segundo seguidor por 20 kΩ.
    """
    v = _nodal([('V', 'a', '0', 0.4), ('OA', 'a', 'oa', 'oa'), ('V', 'b', '0', 0.2), ('OA', 'b', 'ob', 'ob'),
                ('R', 'oa', 'n1', 2e4), ('R', 'n1', 'o1', 8e4), ('OA', '0', 'n1', 'o1'), ('R', 'o1', 'n2', 4e4),
                ('R', 'ob', 'n2', 2e4), ('R', 'n2', 'o', 8e4), ('OA', '0', 'n2', 'o')])  # fmt: skip
    return {'vo [V]': v['o'], 'metodo': 'vo1 = −1.6 V; vo = −80k(vo1/40k + 0.2/20k).'}


def circuito_5_68(rf):
    """Elementos de la figura 5.95 (rf = None: sin el resistor de realimentación global)."""
    elementos = [('V', 's', '0', 1e-2), ('R', 's', 'n1', 5e3), ('R', 'n1', 'o1', 15e3), ('OA', '0', 'n1', 'o1'),
                 ('R', 'n2', '0', 2e3), ('R', 'n2', 'o', 6e3), ('OA', 'o1', 'n2', 'o'),
                 ('R', 'o', '0', 1e3)]  # fmt: skip
    return elementos if rf is None else [*elementos, ('R', 'n1', 'o', rf)]


def problema_5_68():
    """Figura 5.95 sin Rf: inversor de 10 mV (5 kΩ, 15 kΩ) y no inversor (2 kΩ a tierra, 6 kΩ); 1 kΩ de carga."""
    return {'vo [mV]': _nodal(circuito_5_68(None))['o'] * 1e3, 'metodo': 'Producto de ganancias: (−3) · 4 · 10 mV.'}


def problema_5_69():
    """Figura 5.95 con Rf = 10 kΩ de la salida final a la entrada inversora del primer amplificador."""
    return {
        'vo [mV]': _nodal(circuito_5_68(1e4))['o'] * 1e3,
        'metodo': 'vo = 4vo1 y LCK en n1: 10 mV/5k + vo1/15k + vo/10k = 0.',
        'nota': 'El cable de Rf cruza la salida sin puente: se toma unido a ella.',
    }


def problema_5_70():
    """Figura 5.96: sumadores A (1 V y 2 V por 10 kΩ, 30 kΩ) y B (3 V y 4 V por 10 kΩ, 20 kΩ).

    El amplificador C es de diferencia: la salida de A por 20 kΩ a la entrada inversora (40 kΩ de realimentación) y la
    de B por el divisor 60 kΩ–10 kΩ a la no inversora.
    """
    v = _nodal([('V', 'x1', '0', 1.0), ('V', 'x2', '0', 2.0), ('R', 'x1', 'na', 1e4), ('R', 'x2', 'na', 1e4),
                ('R', 'na', 'oa', 3e4), ('OA', '0', 'na', 'oa'), ('V', 'x3', '0', 3.0), ('V', 'x4', '0', 4.0),
                ('R', 'x3', 'nb', 1e4), ('R', 'x4', 'nb', 1e4), ('R', 'nb', 'ob', 2e4), ('OA', '0', 'nb', 'ob'),
                ('R', 'oa', 'nc', 2e4), ('R', 'nc', 'o', 4e4), ('R', 'ob', 'pc', 6e4), ('R', 'pc', '0', 1e4),
                ('OA', 'pc', 'nc', 'o')])  # fmt: skip
    return {'vo [V]': v['o'], 'metodo': 'voA = −9 V, voB = −14 V; C: vp = −2 V y vo = 3vp − 2voA.'}


def problema_5_71():
    """Figura 5.97: inversor de 2 V (5 kΩ, 20 kΩ); seguidor de 3 V y no inversor (30 kΩ a tierra, 50 kΩ).

    Un sumador inversor (100 kΩ) recibe la primera salida por 40 kΩ y la segunda por 80 kΩ.
    """
    v = _nodal([('V', 'a', '0', 2.0), ('R', 'a', 'n1', 5e3), ('R', 'n1', 'o1', 2e4), ('R', 'p1', '0', 1e4),
                ('OA', 'p1', 'n1', 'o1'), ('V', 'b', '0', 3.0), ('OA', 'b', 'of', 'of'), ('R', 'of', 'p2', 1e4),
                ('R', 'n2', '0', 3e4), ('R', 'n2', 'o2', 5e4), ('OA', 'p2', 'n2', 'o2'), ('R', 'o1', 'n3', 4e4),
                ('R', 'o2', 'n3', 8e4), ('R', 'n3', 'o', 1e5), ('R', 'p3', '0', 2e4),
                ('OA', 'p3', 'n3', 'o')])  # fmt: skip
    return {'vo [V]': v['o'], 'metodo': 'vo1 = −8 V, vo2 = 3(1 + 50/30) = 8 V; vo = −100k(vo1/40k + vo2/80k).'}


def problema_5_72():
    """Figura 5.98: seguidor de 0.4 V y un inversor (100 kΩ, 250 kΩ) con 2 kΩ de carga."""
    v = _nodal([('V', 's', '0', 0.4), ('R', 's', 'p1', 2e4), ('OA', 'p1', 'o1', 'o1'), ('R', 'o1', 'n2', 1e5),
                ('R', 'n2', 'o', 25e4), ('OA', '0', 'n2', 'o'), ('R', 'o', '0', 2e3)])  # fmt: skip
    return {'vL [V]': v['o'], 'metodo': 'vL = −(250/100) · 0.4 V.'}


def problema_5_73():
    """Figura 5.99: no inversor de 1.8 V (10 kΩ a tierra, 50 kΩ) seguido de un seguidor con 4 kΩ de carga."""
    v = _nodal([('V', 's', '0', 1.8), ('R', 's', 'p1', 5e3), ('R', 'n1', '0', 1e4), ('R', 'n1', 'o1', 5e4),
                ('OA', 'p1', 'n1', 'o1'), ('OA', 'o1', 'o', 'o'), ('R', 'o', '0', 4e3)])  # fmt: skip
    return {'vL [V]': v['o'], 'metodo': 'vL = (1 + 50/10) · 1.8 V; el seguidor no cambia la tensión.'}


def problema_5_74():
    """Figura 5.100: dos inversores enfrentados: 0.6 V (10 kΩ, 100 kΩ) y 0.4 V (1.6 kΩ, 32 kΩ).

    Un 20 kΩ une las dos salidas; io va de la primera a la segunda.
    """
    v = _nodal([('V', 'a', '0', 0.6), ('R', 'a', 'n1', 1e4), ('R', 'n1', 'o1', 1e5), ('OA', '0', 'n1', 'o1'),
                ('V', 'b', '0', 0.4), ('R', 'b', 'n2', 1.6e3), ('R', 'n2', 'o2', 32e3), ('OA', '0', 'n2', 'o2'),
                ('R', 'o1', 'o2', 2e4)])  # fmt: skip
    return {'io [mA]': (v['o1'] - v['o2']) / 2e4 * 1e3, 'metodo': 'vo1 = −6 V, vo2 = −8 V; io = (vo1 − vo2)/20k.'}


# --- Sección 5.9: análisis de circuitos de amplificadores operacionales con PSpice ---

NOTA_PSPICE = 'El libro pide PSpice; se usa ngspice: la prueba simula la netlist {}.'
LM324 = ('AO', A_LM324, RI_LM324, RO_LM324)
UA741 = ('AO', A_741, RI_741, RO_741)
NOTA_LM324 = (
    'ngspice no trae el macromodelo del LM324: se usa un modelo lineal con A = 10⁵ (100 V/mV, típica de la hoja de '
    'datos), Ri = 2 MΩ y Ro = 50 Ω; las cifras casi no dependen de Ri y Ro.'
)


def problema_5_75():
    """Ejemplo 5.1 (inversor de 10 kΩ y 20 kΩ con vs = 2 V) con un LM324 en lugar del 741."""
    v = _nodal([('V', 's', '0', 2.0), ('R', 's', 'n', 1e4), ('R', 'n', 'o', 2e4), ('AO', '0', 'n', 'o', *LM324[1:])])
    return {
        'vo/vs': v['o'] / 2.0,
        'vo [V]': v['o'],
        'i [mA]': (v['n'] - v['o']) / 2e4 * 1e3,
        'desvío del ideal [ppm]': _ppm(v['o'] / 2.0, -2.0),
        'metodo': 'Modelo lineal del amplificador (Ri, Ro, A·vd) y análisis nodal; i va de la entrada inversora a la '
        'salida por 20 kΩ.',
        'nota': f'{NOTA_LM324} {NOTA_PSPICE.format("problema-5-75.cir")}',
    }


def problema_5_76():
    """Problema 5.19 (figura 5.58) con el modelo del 741 del ejemplo 5.1."""
    v = _nodal(circuito_5_19(UA741))
    io = (v['o·interno'] - v['o']) / RO_741
    return {
        'io [mA]': io * 1e3,
        'desvío del ideal [ppm]': _ppm(io, _nodal(circuito_5_19())['i(o)']),
        'metodo': 'Modelo del 741 (A = 2×10⁵, Ri = 2 MΩ, Ro = 50 Ω); io es la corriente por Ro hacia la salida.',
        'nota': NOTA_PSPICE.format('problema-5-76.cir'),
    }


def problema_5_77():
    """Problema 5.48 (figura 5.80) con el modelo lineal del LM324."""
    v = _nodal(circuito_5_48(LM324))
    return {
        'vo [mV]': v['o'] * 1e3,
        'desvío del ideal [ppm]': _ppm(v['o'], _nodal(circuito_5_48())['o']),
        'metodo': 'Análisis nodal con el modelo lineal del amplificador.',
        'nota': f'{NOTA_LM324} {NOTA_PSPICE.format("problema-5-77.cir")}',
    }


def problema_5_78():
    """Figura 5.101: dos no inversores en cascada.

    El primero tiene 1 V en la entrada no inversora, 10 kΩ a tierra y 20 kΩ; el segundo, 2 V en la no inversora,
    30 kΩ desde la primera salida y 40 kΩ de realimentación.
    """
    v = _nodal([('R', 'n1', '0', 1e4), ('R', 'n1', 'o1', 2e4), ('V', 'p1', '0', 1.0), ('OA', 'p1', 'n1', 'o1'),
                ('R', 'o1', 'n2', 3e4), ('R', 'n2', 'o', 4e4), ('V', 'p2', '0', 2.0),
                ('OA', 'p2', 'n2', 'o')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'metodo': 'vo1 = 3 V; LCK en n2 (a 2 V): (3 − 2)/30k = (2 − vo)/40k.',
        'nota': NOTA_PSPICE.format('problema-5-78.cir'),
    }


def problema_5_79():
    """Figura 5.102: divisor de 5 V (20 kΩ, 10 kΩ) en la entrada no inversora del primer amplificador.

    Su entrada inversora (nodo X) recibe 1 V por 20 kΩ y se une por 10 kΩ a la salida Y de un inversor (40 kΩ) que
    toma vo por 100 kΩ.
    """
    v = _nodal([('V', 'a', '0', 5.0), ('R', 'a', 'p1', 2e4), ('R', 'p1', '0', 1e4), ('V', 'b', '0', 1.0),
                ('R', 'b', 'x', 2e4), ('R', 'x', 'y', 1e4), ('OA', 'p1', 'x', 'o'), ('R', 'o', 'z', 1e5),
                ('R', 'y', 'z', 4e4), ('OA', '0', 'z', 'y')])  # fmt: skip
    return {
        'vo [V]': v['o'],
        'metodo': 'vX = vp1 = 5/3 V; LCK en X da vY = 2 V; el inversor de salida da vo = −vY/0.4.',
        'nota': 'El lazo pasa por dos inversiones y llega a la entrada inversora: la realimentación total es '
        'positiva, así que el punto hallado es inestable en un circuito real: un amplificador real se va a la '
        'saturación negativa, cerca de −15 V con alimentación de ±15 V. '
        f'{NOTA_PSPICE.format("problema-5-79.cir")}',
    }


def problema_5_80():
    """Problema 5.61 (figura 5.88) por simulación."""
    return {
        'vo [V]': _nodal(circuito_5_61())['o'],
        'metodo': 'Análisis nodal con amplificadores ideales.',
        'nota': NOTA_PSPICE.format('problema-5-80.cir'),
    }


def problema_5_81():
    """Ejemplo 5.9: dos no inversores en cascada (3 kΩ y 12 kΩ; 4 kΩ y 10 kΩ) con 20 mV en la entrada.

    io es la corriente del 10 kΩ, de la salida hacia la entrada inversora del segundo amplificador. Modelo LM324.
    """
    v = _nodal([('V', 's', '0', 2e-2), ('R', 'n1', '0', 3e3), ('R', 'n1', 'a', 12e3),
                ('AO', 's', 'n1', 'a', *LM324[1:]),
                ('R', 'b', '0', 4e3), ('R', 'b', 'o', 1e4), ('AO', 'a', 'b', 'o', *LM324[1:])])  # fmt: skip
    return {
        'vo [mV]': v['o'] * 1e3,
        'io [µA]': (v['o'] - v['b']) / 1e4 * 1e6,
        'desvío de vo respecto del ideal [ppm]': _ppm(v['o'], 0.35),
        'metodo': 'Análisis nodal con el modelo lineal; con amplificadores ideales sería vo = 5 · 3.5 · 20 mV.',
        'nota': f'{NOTA_LM324} {NOTA_PSPICE.format("problema-5-81.cir")}',
    }


# --- Sección 5.10: aplicaciones ---


def problema_5_82():
    """CDA de cinco bits con salida de 0 a 7.75 V."""
    lsb = 7.75 / (2**5 - 1)
    return {
        'bit menos significativo [V]': lsb,
        'pesos del MSB al LSB [V]': [lsb * 2**k for k in range(4, -1, -1)],
        'metodo': 'La salida máxima corresponde a 11111 = 31 escalones: 7.75/31 por escalón.',
    }


def cda_5_83(bits):
    """−Vo [V] del CDA de seis bits diseñado (Rf = 10 kΩ, Rk = 10 kΩ·2^(k−1), bits de 1 V)."""
    elementos = [('R', 'n', 'o', 1e4), ('OA', '0', 'n', 'o')]
    for k, b in enumerate(bits):
        elementos += [('V', f'b{k}', '0', float(b)), ('R', f'b{k}', 'n', 1e4 * 2**k)]
    return -_nodal(elementos)['o']


def problema_5_83():
    """Diseño de un CDA de seis bits: sumador inversor con pesos binarios."""
    palabra = next(f'{k:06b}' for k in range(64) if math.isclose(cda_5_83(f'{k:06b}'), 1.1875))
    return {
        'diseño': 'sumador inversor con Rf = 10 kΩ y entradas de 10, 20, 40, 80, 160 y 320 kΩ; bits de 0 o 1 V',
        'a) palabra V1…V6': palabra,
        'b) −Vo [V]': cda_5_83('011011'),
        'c) −Vo máx [V]': cda_5_83('111111'),
        'metodo': '−Vo = V1 + V2/2 + V3/4 + V4/8 + V5/16 + V6/32.',
        'nota': 'Con otra escala (otro Rf o bits de otra tensión) cambian las palabras y los valores.',
    }


def circuito_5_84(palabra, rf, r, terminacion=None):
    """Elementos de la figura 5.103 (escalera con bits de 1 V); terminacion es el resistor final (R en la figura)."""
    terminacion = r if terminacion is None else terminacion
    nodos = 'abcd'
    elementos = [('R', 'a', 'o', rf), ('OA', '0', 'a', 'o'), ('R', 'd', '0', terminacion)]
    for k, bit in enumerate(palabra):
        elementos += [('V', f'x{k}', '0', float(bit)), ('R', f'x{k}', nodos[k], 2 * r)]
        if k < 3:
            elementos.append(('R', nodos[k], nodos[k + 1], r))
    return elementos


def problema_5_84():
    """Figura 5.103: escalera de cuatro bits; cada bit entra por 2R a un nodo de la columna de R; la columna baja a
    tierra por un último R y su nodo superior es la entrada inversora del amplificador (Rf).
    """  # noqa: D205
    return {
        'a) −Vo (figura)': '$\\dfrac{R_f}{R}\\left(\\dfrac{V_1}{2}+\\dfrac{21V_2}{85}+\\dfrac{10V_3}{85}'
        '+\\dfrac{4V_4}{85}\\right)$',
        'b) −Vo 1011, figura [V]': -_nodal(circuito_5_84('1011', 12e3, 1e4))['o'],
        'b) −Vo 0101, figura [V]': -_nodal(circuito_5_84('0101', 12e3, 1e4))['o'],
        'b) −Vo 1011, con 2R al final [V]': -_nodal(circuito_5_84('1011', 12e3, 1e4, 2e4))['o'],
        'b) −Vo 0101, con 2R al final [V]': -_nodal(circuito_5_84('0101', 12e3, 1e4, 2e4))['o'],
        'metodo': 'Superposición: cada bit por separado, con la entrada inversora a 0 V; reducción serie-paralelo '
        'de la escalera.',
        'nota': 'La fórmula de pesos 1/2, 1/4, 1/8, 1/16 sólo vale si el último resistor a tierra es 2R; con el R '
        'de la figura los pesos son los de a). La palabra de b) se imprime con seis bits [0101]: se toma la de '
        'cuatro.',
    }


def problema_5_85():
    """Figura 5.104: no inversor con vs = 2 V, 40 kΩ a tierra y R de realimentación; 10 kΩ de carga con 10 mW."""
    vo = math.sqrt(10e-3 * 1e4)
    r = (vo / 2.0 - 1) * 4e4
    return {'R [kΩ]': r * 1e-3, 'metodo': 'vo² /10k = 10 mW da vo = 10 V; 1 + R/40k = 5.'}


def problema_5_86():
    """Amplificador de instrumentación de ganancia 200 con dos pares de entradas."""
    return {
        'a) vo [V]': 200 * (0.386 - 0.402),
        'b) vo [V]': 200 * (1.011 - 1.002),
        'metodo': 'vo = 200(v2 − v1).',
    }


def ganancia_5_87(r1, r2, r3, r4):
    """Coeficientes (de v1, de v2) de vo en la figura 5.105."""
    return -(r4 / r3) * (1 + r2 / r1), 1 + r4 / r3


def problema_5_87():
    """Figura 5.105: v1 entra a un no inversor (R1 a tierra, R2); su salida va por R3 a un segundo amplificador.

    El segundo tiene R4 de realimentación y v2 en su entrada no inversora.
    """
    return {
        'vo': '$\\left(1+\\dfrac{R_4}{R_3}\\right)v_2-\\dfrac{R_4}{R_3}\\left(1+\\dfrac{R_2}{R_1}\\right)v_1$',
        'como restador': '$\\dfrac{R_4}{R_3}=\\dfrac{R_1}{R_2}$, que da '
        '$v_o=\\left(1+\\dfrac{R_1}{R_2}\\right)(v_2-v_1)$',
        'metodo': 'vo1 = (1 + R2/R1)v1; la segunda etapa es un amplificador de diferencia con vp = v2.',
    }


def circuito_5_88():
    """Elementos de la figura 5.106 con vi = 1 V."""
    return [('V', 'l', '0', 1.0), ('R', 'l', 't', 2e4), ('R', 't', '0', 3e4), ('R', 'l', 'b', 4e4),
            ('R', 'b', '0', 8e4), ('R', 'n1', 'o1', 1e4), ('R', 'n1', 'n2', 2e3), ('R', 'n2', 'o2', 1e4),
            ('OA', 't', 'n1', 'o1'), ('OA', 'b', 'n2', 'o2'), ('R', 'o1', 'n3', 25e3), ('R', 'n3', 'o', 5e5),
            ('R', 'o2', 'p3', 25e3), ('R', 'p3', '0', 5e5), ('OA', 'p3', 'n3', 'o')]  # fmt: skip


def problema_5_88():
    """Figura 5.106: puente (20 kΩ y 30 kΩ arriba, 40 kΩ y 80 kΩ abajo) excitado por vi.

    Sus vértices van a un amplificador de instrumentación de tres amplificadores: 10 kΩ, 2 kΩ y 10 kΩ en la primera
    etapa; 25 kΩ y 500 kΩ en la de diferencia.
    """
    return {
        'vo/vi': _nodal(circuito_5_88())['o'],
        'metodo': 'Las entradas no cargan el puente: vT = 0.6vi, vB = (2/3)vi; vo = (500/25)(1 + 2·10/2)(vB − vT).',
    }


# --- Problemas de mayor extensión ---


def problema_5_89():
    """Diseño de vo = 12vs − 10 con dos amplificadores, una batería de 6 V y resistores."""
    return {
        'etapa 1': 'inversor de vs con 10 kΩ y 120 kΩ: va = −12vs',
        'etapa 2': 'sumador inversor con Rf = 10 kΩ; va por 10 kΩ y la batería de 6 V por 6 kΩ',
        'metodo': 'vo = −(va + 10/6 · 6) = 12vs − 10.',
        'nota': 'Diseño posible, comprobado en la prueba; hay otros.',
    }


def circuito_5_89(vs):
    """Elementos del diseño del problema 5.89."""
    return [('V', 's', '0', vs), ('R', 's', 'n1', 1e4), ('R', 'n1', 'o1', 12e4), ('OA', '0', 'n1', 'o1'),
            ('R', 'o1', 'n2', 1e4), ('V', 'bat', '0', 6.0), ('R', 'bat', 'n2', 6e3), ('R', 'n2', 'o', 1e4),
            ('OA', '0', 'n2', 'o')]  # fmt: skip


def problema_5_90():
    """Figura 5.107: is entra a la entrada inversora (5 kΩ a tierra, 20 kΩ a la salida).

    La salida baja por 4 kΩ y 2 kΩ (io) a tierra; el punto medio va a la entrada no inversora.
    """
    v = _nodal([('I', '0', 'a', 1.0), ('R', 'a', '0', 5e3), ('R', 'a', 'o', 2e4), ('R', 'o', 'b', 4e3),
                ('R', 'b', '0', 2e3), ('OA', 'b', 'a', 'o')])  # fmt: skip
    return {'io/is': v['b'] / 2e3, 'metodo': 'vA = vB; LCK en B (vo = 3vB) y en A: is = vB/5k − 2vB/20k.'}


def problema_5_91():
    """Figura 5.108: is entra al nodo A (entrada no inversora de un seguidor); R1 de A al nodo C.

    C tiene R2 a la salida del seguidor y R2 a tierra (io). R1 = 8 kΩ, R2 = 1 kΩ.
    """
    v = _nodal([('I', '0', 'a', 1.0), ('OA', 'a', 'o', 'o'), ('R', 'a', 'c', 8e3), ('R', 'o', 'c', 1e3),
                ('R', 'c', '0', 1e3)])  # fmt: skip
    return {'io/is': v['c'] / 1e3, 'metodo': 'vo = vA; LCK en A y en C: io = is(1 + R1/R2).'}


def problema_5_92():
    """Figura 5.109: vi a un no inversor (30 kΩ a tierra, 60 kΩ) y a un inversor (20 kΩ, 50 kΩ); RL entre salidas."""
    v = _nodal([('V', 's', '0', 1.0), ('R', 'n1', '0', 3e4), ('R', 'n1', 'o1', 6e4), ('OA', 's', 'n1', 'o1'),
                ('R', 's', 'n2', 2e4), ('R', 'n2', 'o2', 5e4), ('OA', '0', 'n2', 'o2'),
                ('R', 'o1', 'o2', 1e4)])  # fmt: skip
    return {'vo/vi': v['o1'] - v['o2'], 'metodo': 'vo = vo1 − vo2 = 3vi − (−2.5vi); RL no influye.'}


def circuito_5_93(r1, r2, r3, r4, rl):
    """Elementos de la figura 5.110 con vi = 1 V."""
    return [('V', 's', '0', 1.0), ('R', 's', 'n', r1), ('R', 'n', 'o', r3), ('R', 'o', 'b', r4), ('R', 'b', '0', r2),
            ('R', 'b', '0', rl), ('OA', 'b', 'n', 'o')]  # fmt: skip


def problema_5_93():
    """Figura 5.110: vi por R1 a la entrada inversora (R3 a la salida); de la salida, R4 al nodo B.

    B va a la entrada no inversora y tiene R2 y la carga RL a tierra.
    """
    return {
        'A [S]': '$-\\dfrac{1}{R_2}$',
        'iL en general': '$\\dfrac{R_3v_i/R_1}{R_L\\left(R_3/R_1-R_4/R_2\\right)-R_4}$',
        'metodo': 'vn = vB = iL·RL; LCK en la entrada inversora y en B. iL no depende de RL si R3/R1 = R4/R2, y '
        'entonces iL = −vi/R2.',
        'nota': 'La condición que anula RL es R1R4 = R2R3; la impresa, R1R2 = R3R4, no la anula salvo que además '
        'R2 = R4. Se da A con la condición correcta.',
    }
