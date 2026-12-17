"""Soluciones de los problemas de fin de capítulo del capítulo 3, «Métodos de análisis».

Cada función problema_3_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «X(+a, −b)» indica la polaridad marcada de una fuente de tensión y «a→b» una fuente de corriente cuya
flecha va del nodo a al nodo b (la corriente sale de a y entra a b).

Los problemas de análisis nodal plantean sus ecuaciones con _nodal, que escribe la LCK en cada nodo y agrega una
ecuación por cada fuente de tensión (la forma matricial del análisis nodal con supernodos). Los de análisis de lazo
(también llamado análisis de mallas) escriben su matriz de resistencias de lazo a mano y la resuelven con
_lazos; el signo de cada corriente de lazo es el del sentido horario salvo que se diga otra cosa.
"""

import numpy as np

TITULO = 'Métodos de análisis'
ARCHIVO = 'cap03-metodos-de-analisis'
SECCIONES = {
    '3.2 y 3.3': range(1, 33),
    '3.4 y 3.5': range(33, 67),
    '3.6': range(67, 75),
    '3.8': range(75, 84),
    '3.9': range(84, 93),
    'Mayor extensión': range(93, 94),
}
PROBLEMAS = range(1, 94)


def _incognitas(elementos, referencia):
    """Índice de cada incógnita de _nodal: primero las tensiones de nodo y después las corrientes 'i(nombre)'.

    Devuelve el índice y la cantidad de nodos (la fila de la primera ecuación de fuente de tensión).
    """
    nodos = []
    fuentes = []
    for k, (tipo, a, b, *resto) in enumerate(elementos):
        nodos += [n for n in (a, b) if n != referencia and n not in nodos]
        if tipo in 'VE':
            fuentes.append(resto[1] if len(resto) > 1 else f'V{k}')
    for tipo, _, _, valor, *_ in elementos:
        if tipo in 'EF':
            nodos += [x for x in valor if not x.startswith('i(') and x != referencia and x not in nodos]
    indice = {n: k for k, n in enumerate(nodos)}
    indice.update({f'i({f})': len(nodos) + k for k, f in enumerate(fuentes)})
    return indice, len(nodos)


def _nodal(elementos, referencia='0'):
    """Tensiones de nodo y corrientes de las fuentes de tensión de un circuito lineal de cd.

    Cada elemento es una tupla (tipo, a, b, valor[, nombre]):

    - 'R': resistor de valor ohm entre a y b ('G' para una conductancia en S);
    - 'V': fuente de tensión con v_a − v_b = valor; su corriente, de a a b por dentro de la fuente, se devuelve como
      'i(nombre)' (sin nombre se llama V0, V1, … por orden);
    - 'I': fuente de corriente de valor A que sale del nodo a y entra al nodo b;
    - 'E': fuente de tensión dependiente, v_a − v_b = Σ ganancia·x con valor = {x: ganancia};
    - 'F': fuente de corriente dependiente a→b de valor Σ ganancia·x.

    Las variables de control x son nombres de nodo (su tensión) o 'i(nombre)' de una fuente de tensión. Se escribe la
    LCK (corrientes que salen) en cada nodo más una ecuación por fuente de tensión, y se resuelve el sistema.
    """
    indice, fila_fuente = _incognitas(elementos, referencia)
    A = np.zeros((len(indice), len(indice)))
    z = np.zeros(len(indice))

    def sumar(fila, col, valor):
        if fila is not None and col is not None:
            A[fila, col] += valor

    for tipo, a, b, valor, *_ in elementos:
        ia, ib = indice.get(a), indice.get(b)
        if tipo in 'RG':
            g = valor if tipo == 'G' else 1.0 / valor
            sumar(ia, ia, g)
            sumar(ib, ib, g)
            sumar(ia, ib, -g)
            sumar(ib, ia, -g)
        elif tipo == 'I':
            if ia is not None:
                z[ia] -= valor
            if ib is not None:
                z[ib] += valor
        elif tipo == 'F':
            for x, g in valor.items():
                ix = indice.get(x)
                sumar(ia, ix, g)
                sumar(ib, ix, -g)
        else:  # 'V' o 'E'
            j = fila_fuente
            fila_fuente += 1
            sumar(ia, j, 1.0)
            sumar(ib, j, -1.0)
            sumar(j, ia, 1.0)
            sumar(j, ib, -1.0)
            if tipo == 'V':
                z[j] = valor
            else:
                for x, g in valor.items():
                    sumar(j, indice.get(x), -g)
    x = _sin_residuos(np.linalg.solve(A, z))
    return {referencia: 0.0, **{n: float(x[k]) for n, k in indice.items()}}


def _sin_residuos(x):
    """La solución con ceros exactos donde el redondeo dejó residuos (|x| < 10⁻¹² del mayor valor)."""
    return np.where(np.abs(x) < 1e-12 * np.max(np.abs(x)), 0.0, x)


def _lazos(matriz, fuentes):
    """Corrientes de lazo de R·i = v (matriz R, vector de fuentes v).

    Cada fila es la LTK de un lazo (o de un superlazo) con las caídas a la izquierda y las tensiones de fuente a la
    derecha, o la restricción que impone una fuente de corriente sobre las corrientes de lazo.
    """
    x = np.linalg.solve(np.array(matriz, dtype=float), np.array(fuentes, dtype=float))
    return [float(i) for i in _sin_residuos(x)]


def _texto_caras(caras):
    """Caras de un dibujo plano como texto: «{1 Ω, 5 Ω, 3 Ω}, {…}», cada una con los elementos de su contorno."""
    return ', '.join('{' + ', '.join(cara) + '}' for cara in caras)


def _dibujo_plano(ramas, caras):
    """Respuesta de un problema de disposición plana: los lazos (caras internas) y la cara exterior del redibujo."""
    nodos = {n for par in ramas.values() for n in par}
    return {
        'plano': 'sí',
        'lazos': len(ramas) - len(nodos) + 1,
        'lazos del redibujo': _texto_caras(caras[:-1]),
        'contorno exterior': _texto_caras(caras[-1:]),
    }


# --- Secciones 3.2 y 3.3: análisis nodal ---


def problema_3_1():
    """Figura 3.50.

    9 V (+a) y 1 kΩ llegan al nodo n, que tiene 2 kΩ a tierra (Ix hacia abajo) y 4 kΩ hacia el nodo b, sostenido por
    6 V (+b).
    """
    v = _nodal([('V', 'a', '0', 9.0), ('R', 'a', 'n', 1e3), ('R', 'n', '0', 2e3), ('R', 'n', 'b', 4e3),
                ('V', 'b', '0', 6.0)])  # fmt: skip
    return {'Ix [mA]': v['n'] / 2e3 * 1e3, 'metodo': 'LCK en el único nodo libre: (v − 9)/1k + v/2k + (v − 6)/4k = 0.'}


def problema_3_2():
    """Figura 3.51.

    nodos v1 (10 Ω y 5 Ω a tierra) y v2 (4 Ω a tierra y 3 A que entra), unidos por 2 Ω y por una fuente de 6 A que va
    de v1 a v2.
    """
    v = _nodal([('R', 'v1', '0', 10.0), ('R', 'v1', '0', 5.0), ('R', 'v1', 'v2', 2.0), ('I', 'v1', 'v2', 6.0),
                ('R', 'v2', '0', 4.0), ('I', '0', 'v2', 3.0)])  # fmt: skip
    return {'v1 [V]': v['v1'], 'v2 [V]': v['v2'], 'metodo': 'LCK en v1 y v2; sistema 2×2.'}


def problema_3_3():
    """Figura 3.52: un solo nodo vo con 10 A que entra, 2 A que sale y 10, 20, 30 y 60 Ω a tierra (I1 a I4)."""
    vo = (10.0 - 2.0) / (1 / 10 + 1 / 20 + 1 / 30 + 1 / 60)
    return {
        'I1 [A]': vo / 10,
        'I2 [A]': vo / 20,
        'I3 [A]': vo / 30,
        'I4 [A]': vo / 60,
        'vo [V]': vo,
        'metodo': 'LCK en vo: 10 − 2 = vo(1/10 + 1/20 + 1/30 + 1/60); luego ley de Ohm.',
    }


def problema_3_4():
    """Figura 3.53.

    nodo A (4 A que entra, 5 Ω con I1 y 10 Ω con I2) y nodo B (10 Ω con I3, 5 Ω con I4 y 5 A que entra), con una fuente
    de 2 A que lleva corriente de B hacia A.
    """
    va = (4.0 + 2.0) / (1 / 5 + 1 / 10)
    vb = (5.0 - 2.0) / (1 / 10 + 1 / 5)
    return {
        'I1 [A]': va / 5,
        'I2 [A]': va / 10,
        'I3 [A]': vb / 10,
        'I4 [A]': vb / 5,
        'metodo': 'Los dos nodos sólo se acoplan por la fuente de 2 A: LCK en cada uno por separado.',
    }


def problema_3_5():
    """Figura 3.54.

    nodo superior con tres ramas a tierra: 30 V (+ arriba) y 2 kΩ, 20 V (+ arriba) y 5 kΩ, y 4 kΩ (vo).
    """
    vo = (30.0 / 2e3 + 20.0 / 5e3) / (1 / 2e3 + 1 / 5e3 + 1 / 4e3)
    return {'vo [V]': vo, 'metodo': 'LCK en el nodo superior: (vo − 30)/2k + (vo − 20)/5k + vo/4k = 0.'}


def problema_3_6():
    """Figura 3.55.

    12 V (+L) a tierra; 4 Ω de L a vo; 6 Ω de vo a tierra; 10 V (+vo, −R) y 2 Ω de R a tierra.

    I1 baja por la fuente de 12 V, I2 por el 6 Ω e I3 por el 2 Ω.
    """
    v = _nodal([('V', 'L', '0', 12.0, 'V12'), ('R', 'L', 'vo', 4.0), ('R', 'vo', '0', 6.0),
                ('V', 'vo', 'R', 10.0), ('R', 'R', '0', 2.0)])  # fmt: skip
    return {
        'vo [V]': v['vo'],
        'I1 [A]': v['i(V12)'],
        'I2 [A]': v['vo'] / 6,
        'I3 [A]': v['R'] / 2,
        'metodo': 'Supernodo vo–R con vo − vR = 10: (vo − 12)/4 + vo/6 + (vo − 10)/2 = 0.',
    }


def problema_3_7():
    """Figura 3.56: un nodo con 2 A que entra, 10 Ω y 20 Ω a tierra (Vx) y una fuente dependiente 0.2Vx que sale."""
    return {'Vx [V]': 2.0 / (1 / 10 + 1 / 20 + 0.2), 'metodo': 'LCK: 2 = Vx/10 + Vx/20 + 0.2Vx.'}


def problema_3_8():
    """Figura 3.57.

    2 Ω del nodo A a tierra (vo); 3 Ω de A a B; de B baja 3 V (+B) en serie con 1 Ω; 5 Ω de B a C, nodo fijado por la
    fuente dependiente 4vo (+C).
    """
    v = _nodal([('R', 'A', '0', 2.0), ('R', 'A', 'B', 3.0), ('V', 'B', 'D', 3.0), ('R', 'D', '0', 1.0),
                ('R', 'B', 'C', 5.0), ('E', 'C', '0', {'A': 4.0})])  # fmt: skip
    return {'vo [V]': v['A'], 'metodo': 'LCK en A y B con vC = 4vo; sistema 2×2.'}


def problema_3_9():
    """Figura 3.58.

    24 V (+S); 250 Ω de S a A (Ib de S a A); 50 Ω de A a tierra; fuente dependiente 60Ib (+A, −B) y 150 Ω de B a
    tierra.
    """
    v = _nodal([('V', 'S', '0', 24.0), ('R', 'S', 'A', 250.0), ('R', 'A', '0', 50.0),
                ('E', 'A', 'B', {'S': 60 / 250, 'A': -60 / 250}), ('R', 'B', '0', 150.0)])  # fmt: skip
    return {
        'Ib [mA]': (24.0 - v['A']) / 250 * 1e3,
        'metodo': 'Supernodo A–B con vA − vB = 60Ib e Ib = (24 − vA)/250.',
    }


def problema_3_10():
    """Figura 3.59.

    nodos L, M y R. 1 Ω de L a R; 4 A de L a M; fuente dependiente 2Io de M a R; 8 Ω de L a tierra (Io hacia abajo),
    2 Ω de M y 4 Ω de R a tierra.
    """
    v = _nodal([('R', 'L', 'R', 1.0), ('I', 'L', 'M', 4.0), ('F', 'M', 'R', {'L': 2 / 8}), ('R', 'L', '0', 8.0),
                ('R', 'M', '0', 2.0), ('R', 'R', '0', 4.0)])  # fmt: skip
    return {'Io [A]': v['L'] / 8, 'metodo': 'LCK en L, M y R con Io = vL/8; sistema 3×3.'}


def problema_3_11():
    """Figura 3.60: 36 V (+S); 1 Ω de S a Vo; 2 Ω de Vo a tierra; 4 Ω de Vo a T; 12 V con su borne − en T."""
    vo = (36.0 / 1 - 12.0 / 4) / (1 + 1 / 2 + 1 / 4)
    return {
        'vo [V]': vo,
        'p 1 Ω [W]': (36.0 - vo) ** 2 / 1,
        'p 2 Ω [W]': vo**2 / 2,
        'p 4 Ω [W]': (vo + 12.0) ** 2 / 4,
        'metodo': 'LCK en Vo con vT = −12 V: (vo − 36)/1 + vo/2 + (vo + 12)/4 = 0; p = v²/R.',
    }


def problema_3_12():
    """Figura 3.61.

    30 V (+S); 10 Ω de S a A; 2 Ω de A a tierra (Ix); 1 Ω de A a B; fuente dependiente 4Ix que entra a B; 5 Ω de B a
    tierra (Vo).
    """
    v = _nodal([('V', 'S', '0', 30.0), ('R', 'S', 'A', 10.0), ('R', 'A', '0', 2.0), ('R', 'A', 'B', 1.0),
                ('F', '0', 'B', {'A': 4 / 2}), ('R', 'B', '0', 5.0)])  # fmt: skip
    return {'Vo [V]': v['B'], 'metodo': 'LCK en A y B con Ix = vA/2; sistema 2×2.'}


def problema_3_13():
    """Figura 3.62.

    8 Ω de v1 a tierra; de v1 a v2, 2 Ω en serie con 2 V (+ del lado de v1); 4 Ω de v2 a tierra y 3 A que entra a v2.
    """
    v = _nodal([('R', 'v1', '0', 8.0), ('R', 'v1', 'X', 2.0), ('V', 'X', 'v2', 2.0), ('R', 'v2', '0', 4.0),
                ('I', '0', 'v2', 3.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'metodo': 'LCK en v1 y v2; la corriente de la rama serie es (v1 − v2 − 2)/2.',
    }


def problema_3_14():
    """Figura 3.63.

    40 V (+D) y 1 Ω hasta A; 5 A de A a B y 2 Ω de A a B; 4 Ω de B a tierra (vo); 8 Ω de B a C, nodo fijado en −20 V
    por una fuente con su borne − arriba.
    """
    v = _nodal([('V', 'D', '0', 40.0), ('R', 'D', 'A', 1.0), ('I', 'A', 'B', 5.0), ('R', 'A', 'B', 2.0),
                ('R', 'B', '0', 4.0), ('R', 'B', 'C', 8.0), ('V', '0', 'C', 20.0)])  # fmt: skip
    return {'vo [V]': v['B'], 'metodo': 'LCK en A y B; sistema 2×2.'}


def problema_3_15():
    """Figura 3.64 (conductancias en S).

    6 S de L a tierra (io hacia abajo); 10 V (+L, −M); 5 S de M a tierra; 3 S de M a R; 2 A de L a R; 4 A que entra a
    R.
    """
    v = _nodal([('G', 'L', '0', 6.0), ('V', 'L', 'M', 10.0), ('G', 'M', '0', 5.0), ('G', 'M', 'R', 3.0),
                ('I', 'L', 'R', 2.0), ('I', '0', 'R', 4.0)])  # fmt: skip
    return {
        'io [A]': 6.0 * v['L'],
        'p 6 S [W]': 6.0 * v['L'] ** 2,
        'p 5 S [W]': 5.0 * v['M'] ** 2,
        'p 3 S [W]': 3.0 * (v['M'] - v['R']) ** 2,
        'metodo': 'Supernodo L–M y LCK en R; p = Gv².',
    }


def problema_3_16():
    """Figura 3.65 (conductancias en S).

    2 A que entra a v1; 1 S de v1 a tierra; 2 S de v1 a v3; fuente dependiente 2vo (+v1, −v2); 4 S de v2 a tierra (vo =
    v2); 8 S de v2 a v3; 13 V (+v3).
    """
    v = _nodal([('I', '0', 'v1', 2.0), ('G', 'v1', '0', 1.0), ('G', 'v1', 'v3', 2.0), ('E', 'v1', 'v2', {'v2': 2.0}),
                ('G', 'v2', '0', 4.0), ('G', 'v2', 'v3', 8.0), ('V', 'v3', '0', 13.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'v3 = 13 V; supernodo v1–v2 con v1 = 3v2.',
    }


def problema_3_17():
    """Figura 3.66.

    nodo T (conductor superior) con 4 Ω hacia A, 2 Ω hacia B y 8 Ω a tierra; 60 V (+A); 10 Ω de A a B; fuente
    dependiente 3io que entra a B. io es la corriente que sube por el 4 Ω hacia T.
    """
    v = _nodal([('R', 'T', 'A', 4.0), ('R', 'T', 'B', 2.0), ('R', 'T', '0', 8.0), ('V', 'A', '0', 60.0),
                ('R', 'A', 'B', 10.0), ('F', '0', 'B', {'A': 3 / 4, 'T': -3 / 4})])  # fmt: skip
    return {
        'i1 [A]': (60.0 - v['T']) / 4,
        'metodo': 'LCK en T y B con io = (60 − vT)/4.',
        'nota': 'El enunciado pide i1 y la figura sólo marca io; se toma i1 = io.',
    }


def problema_3_18():
    """Figura 3.67.

    10 V con su borne + en el nodo 3 y − en el 1; 2 Ω de 1 a 2 y de 2 a 3; 4 Ω de 1 y 8 Ω de 3 a tierra; 5 A que entra
    al nodo 2.
    """
    v = _nodal([('V', '3', '1', 10.0), ('R', '1', '2', 2.0), ('R', '2', '3', 2.0), ('R', '1', '0', 4.0),
                ('R', '3', '0', 8.0), ('I', '0', '2', 5.0)])  # fmt: skip
    return {'v1 [V]': v['1'], 'v2 [V]': v['2'], 'v3 [V]': v['3'], 'metodo': 'Supernodo 1–3 y LCK en el nodo 2.'}


def problema_3_19():
    """Figura 3.68.

    5 A que entra a v1; 4 Ω de v1 a tierra; 8 Ω de v1 a v2; 2 Ω de v2 a tierra; 4 Ω de v2 a v3; 3 A de v1 a v3 y 2 Ω de
    v1 a v3; de v3 baja 8 Ω en serie con 12 V (+ arriba).
    """
    v = _nodal([('I', '0', 'v1', 5.0), ('R', 'v1', '0', 4.0), ('R', 'v1', 'v2', 8.0), ('R', 'v2', '0', 2.0),
                ('R', 'v2', 'v3', 4.0), ('I', 'v1', 'v3', 3.0), ('R', 'v1', 'v3', 2.0), ('R', 'v3', 'D', 8.0),
                ('V', 'D', '0', 12.0)])  # fmt: skip
    return {'v1 [V]': v['v1'], 'v2 [V]': v['v2'], 'v3 [V]': v['v3'], 'metodo': 'LCK en v1, v2 y v3; sistema 3×3.'}


def problema_3_20():
    """Figura 3.69.

    12 V (+v1, −v3); fuente dependiente 2i (+v1, −v2); 2 Ω de v2 a v3; 4 Ω de v1, 1 Ω de v2 y 4 Ω de v3 a tierra (i
    baja por este último).
    """
    v = _nodal([('V', 'v1', 'v3', 12.0), ('E', 'v1', 'v2', {'v3': 2 / 4}), ('R', 'v2', 'v3', 2.0),
                ('R', 'v1', '0', 4.0), ('R', 'v2', '0', 1.0), ('R', 'v3', '0', 4.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'Un solo supernodo con los tres nodos: v1/4 + v2/1 + v3/4 = 0, v1 − v3 = 12, v1 − v2 = 2(v3/4).',
    }


def problema_3_21():
    """Figura 3.70.

    3 mA que entra a v1; 4 kΩ de v1 a v2; de v1 a v2 también 2 kΩ en serie con la fuente dependiente 3vo (+ del lado de
    v2); 1 kΩ de v2 a tierra (vo = v2).
    """
    v = _nodal([('I', '0', 'v1', 3e-3), ('R', 'v1', 'v2', 4e3), ('R', 'v1', 'X', 2e3),
                ('E', 'v2', 'X', {'v2': 3.0}), ('R', 'v2', '0', 1e3)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'metodo': 'Toda la corriente de la fuente llega a v2: v2 = 3 V; con vX = v2 − 3vo, LCK en v1.',
    }


def problema_3_22():
    """Figura 3.71.

    12 V (+S); 2 Ω de S a v1 (vo, + en S); 4 Ω de v1 a tierra; 3 A de v1 a v2 y 8 Ω de v1 a v2; de v2 baja 1 Ω en serie
    con la fuente dependiente 5vo (− arriba).
    """
    v = _nodal([('V', 'S', '0', 12.0), ('R', 'S', 'v1', 2.0), ('R', 'v1', '0', 4.0), ('I', 'v1', 'v2', 3.0),
                ('R', 'v1', 'v2', 8.0), ('R', 'v2', 'Y', 1.0), ('E', '0', 'Y', {'S': 5.0, 'v1': -5.0})])  # fmt: skip
    return {'v1 [V]': v['v1'], 'v2 [V]': v['v2'], 'metodo': 'LCK en v1 y v2 con vY = −5vo y vo = 12 − v1.'}


def problema_3_23():
    """Figura 3.72.

    30 V (+S); 1 Ω de S a A; 2 Ω de A a tierra (Vo); 4 Ω de A a B; fuente dependiente 2Vo (+B, −C); 16 Ω de C a tierra;
    3 A que entra a C.
    """
    v = _nodal([('V', 'S', '0', 30.0), ('R', 'S', 'A', 1.0), ('R', 'A', '0', 2.0), ('R', 'A', 'B', 4.0),
                ('E', 'B', 'C', {'A': 2.0}), ('R', 'C', '0', 16.0), ('I', '0', 'C', 3.0)])  # fmt: skip
    return {'vo [V]': v['A'], 'metodo': 'LCK en A y en el supernodo B–C con vB − vC = 2Vo.'}


def problema_3_24():
    """Figura 3.73.

    1 Ω de A a tierra; 8 Ω de A a B (Vo, + en A); 4 A de M a A; 2 Ω de M a tierra; 4 Ω de M a B; 2 Ω de B a tierra; 2 A
    de B a C; 1 Ω de C a tierra.
    """
    v = _nodal([('R', 'A', '0', 1.0), ('R', 'A', 'B', 8.0), ('I', 'M', 'A', 4.0), ('R', 'M', '0', 2.0),
                ('R', 'M', 'B', 4.0), ('R', 'B', '0', 2.0), ('I', 'B', 'C', 2.0), ('R', 'C', '0', 1.0)])  # fmt: skip
    return {
        'Vo [V]': v['A'] - v['B'],
        'metodo': 'LCK en A, M y B (el nodo C queda fijado por los 2 A); sistema 3×3.',
    }


def problema_3_25():
    """Figura 3.74.

    4 A que entra a v1; 1 Ω de v1 a v2; 20 Ω de v1 a v4; 8 Ω de v2 a tierra; 10 Ω de v2 a v3 y de v4 a v3; 20 Ω de v3 y
    30 Ω de v4 a tierra.
    """
    v = _nodal([('I', '0', 'v1', 4.0), ('R', 'v1', 'v2', 1.0), ('R', 'v1', 'v4', 20.0), ('R', 'v2', '0', 8.0),
                ('R', 'v2', 'v3', 10.0), ('R', 'v4', 'v3', 10.0), ('R', 'v3', '0', 20.0),
                ('R', 'v4', '0', 30.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'v4 [V]': v['v4'],
        'metodo': 'LCK en los cuatro nodos; G·v = i de 4×4.',
    }


def problema_3_26():
    """Figura 3.75.

    3 A de v1 a v3 y 10 Ω de v1 a v3 (io de v1 a v3); 5 Ω de v1 a v2 y de v2 a v3; ramas a tierra: 20 Ω y 15 V (+
    arriba) desde v1, 5 Ω y la fuente dependiente 4io (+ arriba) desde v2, 15 Ω y 10 V (− arriba) desde v3.
    """
    v = _nodal([('I', 'v1', 'v3', 3.0), ('R', 'v1', 'v3', 10.0), ('R', 'v1', 'v2', 5.0), ('R', 'v2', 'v3', 5.0),
                ('R', 'v1', 'A', 20.0), ('V', 'A', '0', 15.0), ('R', 'v2', 'B', 5.0),
                ('E', 'B', '0', {'v1': 0.4, 'v3': -0.4}), ('R', 'v3', 'C', 15.0),
                ('V', '0', 'C', 10.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'LCK en v1, v2 y v3 con io = (v1 − v3)/10; sistema 3×3.',
    }


def problema_3_27():
    """Figura 3.76 (conductancias en S).

    2 A que entra a v1 y 4 A que entra a v3; 2 S de v1 y de v3 a tierra; 1 S de v1 a v2 y de v2 a v3; 4 S de v2 a
    tierra (io = 4v2); 4 S de v1 a v3 y fuente dependiente io de v1 a v3.
    """
    v = _nodal([('I', '0', 'v1', 2.0), ('I', '0', 'v3', 4.0), ('G', 'v1', '0', 2.0), ('G', 'v3', '0', 2.0),
                ('G', 'v1', 'v2', 1.0), ('G', 'v2', 'v3', 1.0), ('G', 'v2', '0', 4.0), ('G', 'v1', 'v3', 4.0),
                ('F', 'v1', 'v3', {'v2': 4.0})])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'LCK en v1, v2 y v3 con io = 4v2; sistema 3×3.',
    }


def problema_3_28():
    """Figura 3.77, con la referencia en el nodo central.

    10 Ω de c a d; 5 Ω de c a tierra; 4 Ω de c a b; 20 Ω de d y 8 Ω de b a tierra; 16 Ω de a a tierra; de d baja 4 Ω y
    30 V (+ abajo, en a); de b baja 8 Ω y 45 V (+ arriba).
    """
    v = _nodal([('R', 'c', 'd', 10.0), ('R', 'c', '0', 5.0), ('R', 'c', 'b', 4.0), ('R', 'd', '0', 20.0),
                ('R', 'b', '0', 8.0), ('R', 'a', '0', 16.0), ('R', 'd', 'P', 4.0), ('V', 'a', 'P', 30.0),
                ('R', 'b', 'Q', 8.0), ('V', 'Q', 'a', 45.0)])  # fmt: skip
    return {
        'va [V]': v['a'],
        'vb [V]': v['b'],
        'vc [V]': v['c'],
        'vd [V]': v['d'],
        'metodo': 'LCK en a, b, c y d (cada fuente en serie con su resistor); sistema 4×4.',
    }


def problema_3_29():
    """Figura 3.78 (conductancias en S).

    1 S de V1 a V4 y de V4 a V3; 2 A que entra a V4 y 3 S de V4 a tierra; 5 A que sale de V1; 2 S de V1 y de V2 a
    tierra; 1 S de V1 a V2; 4 S de V2 a V3; 6 A que entra a V3.
    """
    v = _nodal([('G', 'V1', 'V4', 1.0), ('G', 'V4', 'V3', 1.0), ('I', '0', 'V4', 2.0), ('G', 'V4', '0', 3.0),
                ('I', 'V1', '0', 5.0), ('G', 'V1', '0', 2.0), ('G', 'V2', '0', 2.0), ('G', 'V1', 'V2', 1.0),
                ('G', 'V2', 'V3', 4.0), ('I', '0', 'V3', 6.0)])  # fmt: skip
    return {
        'V1 [V]': v['V1'],
        'V2 [V]': v['V2'],
        'V3 [V]': v['V3'],
        'V4 [V]': v['V4'],
        'metodo': 'LCK en los cuatro nodos; G·v = i de 4×4.',
    }


def problema_3_30():
    """Figura 3.79, leída con los cruces de los dos conductores verticales sin conexión.

    100 V (+S) y 10 Ω hasta n1; 20 Ω de n1 a D; fuente dependiente 4vo (+D). Un conductor vertical une tierra con el
    40 Ω (Io sube por él); el 40 Ω sigue a P y la fuente de 120 V (−P) vuelve a tierra por el otro conductor vertical.
    La fuente dependiente 2Io entra al nodo vo, que tiene 80 Ω a tierra.
    """
    v = _nodal([('V', 'S', '0', 100.0), ('R', 'S', 'n1', 10.0), ('R', 'n1', 'D', 20.0),
                ('E', 'D', '0', {'vo': 4.0}), ('R', '0', 'P', 40.0), ('V', '0', 'P', 120.0),
                ('F', '0', 'vo', {'P': -2 / 40}), ('R', 'vo', '0', 80.0)])  # fmt: skip
    return {
        'vo [V]': v['vo'],
        'Io [A]': -v['P'] / 40,
        'metodo': 'LTK en el lazo 40 Ω–120 V: Io = 120/40; LCK en vo: vo = 80·2Io.',
        'nota': 'Los dos conductores verticales cruzan las líneas horizontales de n1 y de vo sin punto ni salto. '
        'El libro dibuja un salto en los cruces sin unión (figura 3.77), así que por su convención serían uniones; '
        'pero entonces n1 y vo quedarían en cortocircuito con tierra (vo = 0) e Io seguiría valiendo 3 A. Se toman '
        'como cruces sin conexión, la única lectura en que vo no se anula.',
    }


def problema_3_31():
    """Figura 3.80.

    1 A que entra a v1; 4 Ω de v1 a tierra; fuente dependiente 4Io (−v1, +v2); 1 Ω de v2 a tierra; fuente dependiente
    2vo de v3 a v2; 1 Ω de v1 a v3 (vo, + en v1); 4 Ω de v3 a tierra (Io hacia abajo); 2 Ω de v3 a T, con 10 V (+T).
    """
    v = _nodal([('I', '0', 'v1', 1.0), ('R', 'v1', '0', 4.0), ('E', 'v2', 'v1', {'v3': 1.0}), ('R', 'v2', '0', 1.0),
                ('F', 'v3', 'v2', {'v1': 2.0, 'v3': -2.0}), ('R', 'v1', 'v3', 1.0), ('R', 'v3', '0', 4.0),
                ('R', 'v3', 'T', 2.0), ('V', 'T', '0', 10.0)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'Supernodo v1–v2 con v2 − v1 = 4Io = v3 y LCK en v3; vo = v1 − v3.',
    }


def problema_3_32():
    """Figura 3.81.

    4 mA que entra a v1; 5 kΩ de v1 a v3; 10 V (−v1, +v2); 20 V (+v2, −v3); 12 V (+v2) a tierra; 10 kΩ de v3 a tierra.
    """
    v = _nodal([('I', '0', 'v1', 4e-3), ('R', 'v1', 'v3', 5e3), ('V', 'v2', 'v1', 10.0), ('V', 'v2', 'v3', 20.0),
                ('V', 'v2', '0', 12.0), ('R', 'v3', '0', 10e3)])  # fmt: skip
    return {
        'v1 [V]': v['v1'],
        'v2 [V]': v['v2'],
        'v3 [V]': v['v3'],
        'metodo': 'Las tres fuentes de tensión fijan los nodos: v2 = 12, v1 = v2 − 10, v3 = v2 − 20.',
    }


# --- Secciones 3.4 y 3.5: análisis de lazo ---

# Grafos de las figuras 3.82 y 3.83: {elemento: (nodo, nodo)} y las caras de un redibujo sin cruces (la última es el
# contorno exterior). Los nodos se nombran en las notas de cada función.
RAMAS_3_33A = {
    '1 Ω': ('A', 'B'), '3 Ω': ('A', 'D'), '2 Ω': ('A', 'C'), '4 Ω': ('B', 'C'), '5 Ω': ('B', 'D'),
    '6 Ω': ('C', 'D'), '2 A': ('C', 'B'),
}  # fmt: skip
CARAS_3_33A = [
    ['1 Ω', '5 Ω', '3 Ω'], ['4 Ω', '6 Ω', '5 Ω'], ['2 Ω', '3 Ω', '6 Ω'], ['4 Ω', '2 A'], ['1 Ω', '2 A', '2 Ω'],
]  # fmt: skip
RAMAS_3_33B = {
    '12 V': ('a', 'd'), '3 Ω': ('a', 'b'), '2 Ω': ('b', 'c'), '1 Ω': ('d', 'c'), '4 Ω': ('a', 'c'), '5 Ω': ('b', 'd'),
}  # fmt: skip
CARAS_3_33B = [['3 Ω', '5 Ω', '12 V'], ['2 Ω', '1 Ω', '5 Ω'], ['4 Ω', '12 V', '1 Ω'], ['3 Ω', '2 Ω', '4 Ω']]
RAMAS_3_34A = {
    '1 Ω': ('A', 'E'), '10 V': ('E', 'C'), '2 Ω': ('A', 'B'), '3 Ω': ('B', 'D'), '4 Ω': ('C', 'D'),
    '7 Ω': ('E', 'B'), '5 Ω': ('B', 'C'), '6 Ω': ('A', 'D'),
}  # fmt: skip
CARAS_3_34A = [
    ['1 Ω', '7 Ω', '2 Ω'], ['10 V', '5 Ω', '7 Ω'], ['4 Ω', '3 Ω', '5 Ω'], ['6 Ω', '2 Ω', '3 Ω'],
    ['1 Ω', '10 V', '4 Ω', '6 Ω'],
]  # fmt: skip
RAMAS_3_34B = {
    '8 Ω': ('A', 'B'), '5 Ω': ('A', 'M'), '4 Ω': ('M', 'B'), '7 Ω': ('M', 'C'), '6 Ω': ('A', 'D'), '1 Ω': ('A', 'C'),
    '2 Ω': ('C', 'D'), '3 Ω': ('B', 'D'), '4 A': ('C', 'B'),
}  # fmt: skip
CARAS_3_34B = [
    ['8 Ω', '4 Ω', '5 Ω'], ['4 A', '7 Ω', '4 Ω'], ['1 Ω', '5 Ω', '7 Ω'], ['8 Ω', '3 Ω', '6 Ω'],
    ['4 A', '2 Ω', '3 Ω'], ['1 Ω', '6 Ω', '2 Ω'],
]  # fmt: skip


def problema_3_33():
    """Figura 3.82.

    dos circuitos dibujados con un cruce.

    a) Nodos A (esquina superior izquierda), B (conductor superior a la derecha del 1 Ω, con el lateral derecho), C
    (conductor inferior izquierdo) y D (pie del 5 Ω): 1 Ω A–B, 3 Ω A–D, 2 Ω A–C, 4 Ω B–C, 5 Ω B–D, 6 Ω C–D y la fuente
    de 2 A entre C y B. b) Cuatro esquinas a, b, c, d (en sentido horario desde arriba a la izquierda): 12 V a–d, 3 Ω
    a–b, 2 Ω b–c, 1 Ω d–c y las diagonales 4 Ω a–c y 5 Ω b–d.
    """
    a = _dibujo_plano(RAMAS_3_33A, CARAS_3_33A)
    b = _dibujo_plano(RAMAS_3_33B, CARAS_3_33B)
    return {
        **{f'a) {k}': v for k, v in a.items()},
        **{f'b) {k}': v for k, v in b.items()},
        'metodo': 'Los dos tienen 4 nodos (el a, un K4 con una rama doble; el b, un K4): basta llevar una rama '
        'fuera del contorno para quitar el cruce.',
        'nota': 'Todo grafo de 4 nodos es plano. El redibujo se da por sus lazos, cada uno con los elementos de su '
        'contorno.',
    }


def problema_3_34():
    """Figura 3.83.

    otros dos circuitos con cruces.

    a) Nodos A (arriba a la izquierda, con el arranque de la diagonal), E (entre el 1 Ω y la fuente), B (esquina
    superior derecha), C (conductor inferior izquierdo) y D (esquina inferior derecha): 1 Ω A–E, 10 V E–C, 2 Ω A–B, 3 Ω
    B–D, 4 Ω C–D, 7 Ω E–B, 5 Ω B–C y 6 Ω A–D. b) Nodos A (lado izquierdo, sobre el 1 Ω), B (lado derecho, con el 8 Ω,
    el 3 Ω y la fuente), M (unión 5 Ω–4 Ω–7 Ω), C (abajo a la izquierda) y D (abajo a la derecha): 8 Ω A–B, 5 Ω A–M,
    4 Ω M–B, 7 Ω M–C, 6 Ω A–D, 1 Ω A–C, 2 Ω C–D, 3 Ω B–D y 4 A de C a B.
    """
    a = _dibujo_plano(RAMAS_3_34A, CARAS_3_34A)
    b = _dibujo_plano(RAMAS_3_34B, CARAS_3_34B)
    return {
        **{f'a) {k}': v for k, v in a.items()},
        **{f'b) {k}': v for k, v in b.items()},
        'metodo': 'a) es una rueda: B al centro y A–E–C–D en el contorno. b) es un K5 sin la rama M–D: triángulo '
        'A–B–C con M adentro y D afuera.',
        'nota': 'Con 5 nodos, sólo el K5 completo no es plano, y ninguno de los dos lo es. En b) la línea del 4 Ω '
        'toca el lateral derecho sin salto y se toma como unión; si fuera un cruce, el circuito también es plano.',
    }


def problema_3_35():
    """El circuito del 3.5 (figura 3.54) por lazos.

    i1 en la ventana izquierda (30 V, 2 kΩ, 20 V, 5 kΩ) e i2 en la derecha (20 V, 5 kΩ, 4 kΩ), ambas en sentido
    horario.
    """
    i1, i2 = _lazos([[7e3, -5e3], [-5e3, 9e3]], [30.0 - 20.0, 20.0])
    return {'vo [V]': 4e3 * i2, 'metodo': 'LTK en los dos lazos: 7k i1 − 5k i2 = 10, −5k i1 + 9k i2 = 20; vo = 4k i2.'}


def problema_3_36():
    """El circuito del 3.6 (figura 3.55) por lazos.

    i1 a la izquierda (12 V, 4 Ω, 6 Ω) e i2 a la derecha (6 Ω, 10 V, 2 Ω), en sentido horario.
    """
    i1, i2 = _lazos([[10.0, -6.0], [-6.0, 8.0]], [12.0, -10.0])
    return {
        'vo [V]': 6.0 * (i1 - i2),
        'I1 [A]': -i1,
        'I2 [A]': i1 - i2,
        'I3 [A]': i2,
        'metodo': 'LTK: 10 i1 − 6 i2 = 12, −6 i1 + 8 i2 = −10; vo = 6(i1 − i2).',
    }


def problema_3_37():
    """El circuito del 3.8 (figura 3.57) por lazos.

    i1 a la izquierda (2 Ω, 3 Ω, 3 V y 1 Ω) e i2 a la derecha (3 V y 1 Ω, 5 Ω, 4vo); vo = −2 i1 porque i1 sube por el
    2 Ω.
    """
    i1, _ = _lazos([[6.0, -1.0], [-9.0, 6.0]], [-3.0, 3.0])
    return {'vo [V]': -2.0 * i1, 'metodo': 'LTK con vo = −2 i1: 6 i1 − i2 = −3, −9 i1 + 6 i2 = 3.'}


def problema_3_38():
    """Figura 3.84, grilla de cuatro ventanas.

    Arriba: 4 Ω y 3 Ω en el borde superior, 24 V (+ arriba) a la izquierda, 4 A hacia arriba en el centro, 1 Ω a la
    derecha. Fila media: 2 Ω y 2 Ω. Abajo: 1 Ω a la izquierda, 1 Ω central con Io hacia abajo, 9 V (+ arriba) a la
    derecha, y en el borde inferior 2 A hacia la derecha y 4 Ω. Lazos horarios i1, i2 (arriba) e i3, i4 (abajo).
    """
    i1, i2, i3, i4 = _lazos(
        [[6, 6, -2, -2], [-1, 1, 0, 0], [0, 0, 1, 0], [0, -2, -1, 7]],
        [24, 4, -2, -9],
    )
    return {
        'Io [A]': i3 - i4,
        'metodo': 'Superlazo i1–i2 con i2 − i1 = 4; i3 = −2 por la fuente de 2 A; LTK en i4; Io = i3 − i4.',
    }


def problema_3_39():
    """Figura 3.85.

    10 V (+ arriba), 4 Ω y la fuente dependiente 2Ix (+ a la derecha) en el lazo izquierdo; 6 Ω central con Ix hacia
    abajo; 2 Ω y 12 V (+ arriba) en el lazo derecho.
    """
    i1, i2 = _lazos([[8.0, -4.0], [-6.0, 8.0]], [10.0, -12.0])
    return {'i1 [A]': i1, 'i2 [A]': i2, 'metodo': 'LTK con Ix = i1 − i2: 8 i1 − 4 i2 = 10, −6 i1 + 8 i2 = −12.'}


def problema_3_40():
    """Figura 3.86.

    30 V y 2 kΩ alimentan un puente: 6 kΩ en las dos ramas superiores, 4 kΩ en las dos inferiores y 2 kΩ entre los
    nodos laterales. Lazos: i1 por la fuente, i2 en el triángulo superior, i3 en el inferior.
    """
    i1, _, _ = _lazos(
        [[12e3, -6e3, -4e3], [-6e3, 14e3, -2e3], [-4e3, -2e3, 10e3]],
        [30.0, 0.0, 0.0],
    )
    return {
        'io [mA]': i1 * 1e3,
        'metodo': 'LTK en los tres lazos; io = i1.',
        'nota': 'El puente está equilibrado (6/4 = 6/4): el 2 kΩ no conduce e io = 30/(2k + 10k ∥ 10k).',
    }


def problema_3_41():
    """Figura 3.87.

    10 Ω arriba; en la fila media, 2 Ω y 6 V (+ a la izquierda); rama central 1 Ω y 8 V (+ arriba) con i hacia arriba;
    4 Ω y 5 Ω en los laterales. Lazos: i1 arriba, i2 abajo a la izquierda, i3 abajo a la derecha.
    """
    _, i2, i3 = _lazos([[12, -2, 0], [-2, 7, -1], [0, -1, 6]], [6, -8, 2])
    return {'i [A]': i3 - i2, 'metodo': 'LTK en los tres lazos; i = i3 − i2.'}


def problema_3_42():
    """Figura 3.88.

    12 V (+ arriba), 20 Ω, 30 Ω vertical, 30 Ω, 40 Ω vertical, 10 Ω y 6 V (− arriba); en el borde inferior del lazo
    central, 8 V (+ a la izquierda).
    """
    i1, i2, i3 = _lazos([[50, -30, 0], [-30, 100, -40], [0, -40, 50]], [12, 8, 6])
    return {'i1 [A]': i1, 'i2 [A]': i2, 'i3 [A]': i3, 'metodo': 'LTK en los tres lazos; sistema 3×3.'}


def problema_3_43():
    """Figura 3.89.

    dos fuentes de 80 V en serie a la izquierda; 20 Ω arriba y abajo; una estrella de 20 Ω (al punto medio de las
    fuentes), 30 Ω y 30 Ω; 30 Ω en el lado derecho (vab, io hacia abajo). Lazos: i1 arriba, i2 abajo, i3 en el
    triángulo derecho.
    """
    _, _, i3 = _lazos([[70, -20, -30], [-20, 70, -30], [-30, -30, 90]], [80, 80, 0])
    return {'vab [V]': 30.0 * i3, 'io [A]': i3, 'metodo': 'LTK en los tres lazos; io = i3 y vab = 30 io.'}


def problema_3_44():
    """Figura 3.90.

    6 V (+ a la izquierda) arriba, 2 Ω y 5 Ω a la izquierda, 1 Ω horizontal (io hacia la derecha), 4 Ω vertical, 3 A
    hacia arriba y 12 V (+ arriba) a la derecha. Lazos: i1 arriba a la izquierda, i2 abajo a la izquierda, i3 el de la
    derecha.
    """
    i1, i2, _ = _lazos([[7, -1, -4], [0, -1, 1], [-5, 6, 4]], [-6, 3, -12])
    return {'io [A]': i2 - i1, 'metodo': 'Superlazo i2–i3 con i3 − i2 = 3 y LTK en i1; io = i2 − i1.'}


def problema_3_45():
    """Figura 3.91.

    4 Ω y 8 Ω arriba con 4 A hacia arriba entre ellos; 2 Ω y 6 Ω en la fila media; 30 V (+ arriba) a la izquierda, con
    i saliendo por su borne +; 3 Ω y 1 Ω a tierra. Lazos i1, i2 arriba e i3, i4 abajo.
    """
    _, _, i3, _ = _lazos(
        [[6, 14, -2, -6], [-1, 1, 0, 0], [-2, 0, 5, -3], [0, -6, -3, 10]],
        [0, 4, 30, 0],
    )
    return {'i [A]': i3, 'metodo': 'Superlazo i1–i2 con i2 − i1 = 4 y LTK en i3 e i4; i = i3.'}


def problema_3_46():
    """Figura 3.92: 12 V (+ arriba), 3 Ω (vo), 8 Ω central, 6 Ω y la fuente dependiente 2vo (+ arriba)."""
    i1, i2 = _lazos([[11.0, -8.0], [-2.0, 14.0]], [12.0, 0.0])
    return {'i1 [A]': i1, 'i2 [A]': i2, 'metodo': 'LTK con vo = 3 i1: 11 i1 − 8 i2 = 12, −2 i1 + 14 i2 = 0.'}


def problema_3_47():
    """El circuito del 3.19 (figura 3.68) por lazos.

    Lazos horarios: iA = 5 A (entre la fuente de 5 A y el 4 Ω), iB = 3 A (entre la fuente de 3 A y el 2 Ω), iC entre el
    2 Ω superior y los 8 Ω–4 Ω, iD con 4 Ω, 8 Ω y 2 Ω, iE con 2 Ω, 4 Ω, 8 Ω y 12 V.
    """
    i_c, i_d, i_e = _lazos([[14, -8, -4], [-8, 14, -2], [-4, -2, 14]], [6, 20, -12])
    return {
        'v1 [V]': 4.0 * (5.0 - i_d),
        'v2 [V]': 2.0 * (i_d - i_e),
        'v3 [V]': 12.0 + 8.0 * i_e,
        'metodo': 'Las dos fuentes de corriente fijan iA = 5 e iB = 3; LTK en iC, iD, iE; tensiones por ley de Ohm.',
    }


def problema_3_48():
    """Figura 3.93 (kΩ y mA).

    3 kΩ arriba; fila media 4 kΩ, 2 kΩ, 5 kΩ; 12 V (+ arriba) a la izquierda; 1 kΩ y 8 V (+ arriba) en una rama
    vertical; 10 kΩ en otra; 6 V (− arriba) a la derecha. Lazos i1, i2, i3 abajo, i4 arriba.
    """
    _, i2, i3, _ = _lazos(
        [[5, -1, 0, -4], [-1, 13, -10, -2], [0, -10, 15, -5], [-4, -2, -5, 14]],
        [4, 8, 6, 0],
    )
    return {
        'i 10 kΩ [mA]': i2 - i3,
        'metodo': 'LTK en los cuatro lazos (en kΩ y mA); la corriente que baja es i2 − i3.',
    }


def problema_3_49():
    """Figura 3.94.

    3 Ω arriba; 1 Ω y 2 Ω en la fila media con el nodo vo entre ellos; 2 Ω a la izquierda (io hacia abajo); fuente
    dependiente 2io que entra a vo desde tierra; 16 V (+ arriba) a la derecha.
    """
    i1, i2, i3 = _lazos([[1, 1, 0], [3, 2, -3], [-1, -2, 6]], [0, -16, 0])
    return {
        'vo [V]': 16.0 + 2.0 * (i2 - i3),
        'io [A]': -i1,
        'metodo': 'Superlazo de los dos lazos inferiores con i2 − i1 = 2io e io = −i1; LTK en el lazo superior.',
    }


def problema_3_50():
    """Figura 3.95.

    el mismo circuito del 3.17 (figura 3.66). Lazos: i1 con 4 Ω, 2 Ω y 10 Ω (i1 = io); i2 con 60 V, 10 Ω y la fuente
    3io; i3 con 2 Ω, 8 Ω y la fuente 3io.
    """
    i1, _, _ = _lazos([[16, -10, -2], [-3, -1, 1], [-12, 10, 10]], [0, 0, 60])
    return {'io [A]': i1, 'metodo': 'Superlazo i2–i3 con i3 − i2 = 3io y LTK en i1; io = i1.'}


def problema_3_51():
    """Figura 3.96.

    el mismo circuito del 3.14 (figura 3.63). Lazo superior con la fuente de 5 A (i1 = 5 A); lazo inferior izquierdo
    con 40 V, 1 Ω, 2 Ω y 4 Ω; lazo inferior derecho con 4 Ω, 8 Ω y la fuente de 20 V (− arriba).
    """
    i2, i3 = _lazos([[7.0, -4.0], [-4.0, 12.0]], [50.0, 20.0])
    return {'vo [V]': 4.0 * (i2 - i3), 'metodo': 'i1 = 5 A; LTK en los dos lazos inferiores; vo = 4(i2 − i3).'}


def problema_3_52():
    """Figura 3.97.

    12 V (+ arriba) a la izquierda; 2 Ω (vo) y 4 Ω en la rama central; 8 Ω arriba a la derecha; 3 A hacia la derecha
    entre los lazos de la derecha; fuente dependiente 2vo (+ arriba) abajo a la derecha.
    """
    i1, i2, i3 = _lazos([[6, -2, -4], [0, -1, 1], [-2, 6, 4]], [12, 3, 0])
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'metodo': 'Superlazo i2–i3 con i3 − i2 = 3 y vo = 2(i1 − i2); LTK en i1.',
    }


def problema_3_53():
    """Figura 3.98 (kΩ y mA).

    cinco lazos horarios. I1: 12 V, 1 kΩ, 3 kΩ; I2: 4 kΩ y 3 kΩ; I3: 6 kΩ, 8 kΩ vertical, 1 kΩ; I4: 8 kΩ, la fuente de
    3 mA (hacia arriba en el borde derecho), 4 kΩ y 8 kΩ vertical; I5: 2 kΩ, 8 kΩ, 6 kΩ.
    """
    i = _lazos(
        [[4, -3, -1, 0, 0], [-3, 7, 0, -4, 0], [-1, 0, 15, -8, -6], [0, 0, 0, 1, 0], [0, 0, -6, -8, 16]],
        [12, 0, 0, -3, 0],
    )
    return {
        **{f'I{k + 1} [mA]': x for k, x in enumerate(i)},
        'metodo': 'I4 = −3 mA por la fuente del borde; LTK en los otros cuatro lazos (en kΩ y mA).',
    }


def problema_3_54():
    """Figura 3.99 (kΩ y mA).

    12 V (+ arriba) a la izquierda; tres resistores de 1 kΩ arriba; 1 kΩ con 10 V (+ arriba) entre los lazos 1 y 2;
    1 kΩ entre los lazos 2 y 3; 12 V con el borne − arriba a la derecha.
    """
    i1, i2, i3 = _lazos([[2, -1, 0], [-1, 3, -1], [0, -1, 2]], [2, 10, 12])
    return {'i1 [mA]': i1, 'i2 [mA]': i2, 'i3 [mA]': i3, 'metodo': 'LTK en los tres lazos (en kΩ y mA).'}


def problema_3_55():
    """Figura 3.100.

    rectángulo con esquinas TL, TR, BL y BR (tierra) y las dos diagonales unidas en el centro X.

    Lados: 10 V (+TL, −TR) arriba, 4 A de BL a TL a la izquierda, 2 Ω a la derecha, 8 V (+BL, −BR) abajo. Diagonales
    desde X: 6 Ω a TL (I1 de X a TL), 12 Ω a BL (I2 de X a BL), 4 Ω a BR (I3 de X a BR) y una fuente de 1 A de TR a X.
    """
    v = _nodal([('V', 'TL', 'TR', 10.0), ('I', 'BL', 'TL', 4.0), ('R', 'TR', '0', 2.0), ('V', 'BL', '0', 8.0),
                ('R', 'X', 'TL', 6.0), ('R', 'X', 'BL', 12.0), ('R', 'X', '0', 4.0),
                ('I', 'TR', 'X', 1.0)])  # fmt: skip
    return {
        'I1 [A]': (v['X'] - v['TL']) / 6,
        'I2 [A]': round((v['X'] - v['BL']) / 12, 12),
        'I3 [A]': v['X'] / 4,
        'metodo': 'Supernodo TL–TR (vTL − vTR = 10), vBL = 8 V y LCK en X: vTR = 4 V, vX = 8 V.',
        'nota': 'Las diagonales se cruzan sin salto: se toma el cruce como nodo, al que llegan las cuatro ramas '
        'con I1, I2, I3 y la fuente de 1 A. Se resolvió por nodos, más corto que por lazos.',
    }


def problema_3_56():
    """Figura 3.101.

    12 V (+ arriba) a la izquierda; 2 Ω arriba (v1); en la fila media, 2 Ω, nodo M y 2 Ω; 2 Ω de M a tierra y 2 Ω a la
    derecha (v2). Lazos: i1 abajo a la izquierda, i2 abajo a la derecha, i3 arriba.
    """
    _, i2, i3 = _lazos([[4, -2, -2], [-2, 6, -2], [-2, -2, 6]], [12, 0, 0])
    return {'v1 [V]': 2.0 * i3, 'v2 [V]': 2.0 * i2, 'metodo': 'LTK en los tres lazos; v1 = 2 i3, v2 = 2 i2.'}


def problema_3_57():
    """Figura 3.102: 100 V alimentan R ∥ 3 kΩ (V1) en serie con 4 kΩ (V2); la corriente de la serie es io = 18 mA."""
    io = 18e-3
    v2 = 4e3 * io
    v1 = 100.0 - v2
    r_par = v1 / io
    return {
        'R [kΩ]': 1.0 / (1.0 / r_par - 1.0 / 3e3) / 1e3,
        'V1 [V]': v1,
        'V2 [V]': v2,
        'metodo': 'Un solo lazo: V2 = 4k·io, V1 = 100 − V2 y R ∥ 3k = V1/io.',
    }


def problema_3_58():
    """Figura 3.103.

    círculo con un nodo central C y tres nodos en la circunferencia (P a la izquierda, Q a la derecha y B abajo). Arcos
    de 30 Ω entre P y Q, P y B, Q y B; 10 Ω de P y de Q al centro; 120 V (+C) de C a B. Lazos horarios i1 (izquierda),
    i2 (arriba) e i3 (derecha).
    """
    i1, i2, i3 = _lazos([[40, -10, 0], [-10, 50, -10], [0, -10, 40]], [-120, 0, 120])
    return {
        'i1 [A]': i1,
        'i2 [A]': i2,
        'i3 [A]': i3,
        'metodo': 'LTK en los tres lazos; por simetría i2 = 0 e i3 = −i1.',
    }


def problema_3_59():
    """El circuito del 3.30 (figura 3.79) por lazos, con la misma lectura de los cruces.

    lazo A (100 V, 10 Ω, 20 Ω, 4vo), lazo B (40 Ω y 120 V, Io) y lazo C (2Io y 80 Ω).
    """
    io = 120.0 / 40.0  # lazo B
    i_c = 2.0 * io  # lazo C: la fuente dependiente fija su corriente
    vo = 80.0 * i_c
    return {
        'vo [V]': vo,
        'Io [A]': io,
        'metodo': 'LTK en el lazo B: 40 Io = 120; el lazo C lleva 2Io y vo = 80·2Io.',
        'nota': 'Igual que en el 3.30, los cruces de los conductores verticales se toman sin conexión.',
    }


def problema_3_60():
    """Figura 3.104.

    fuente dependiente 0.5io arriba, de izquierda a derecha; 4 Ω y 8 Ω en la fila media; 1 Ω a la izquierda (io hacia
    abajo), 10 V (+ arriba) al centro y 2 Ω a la derecha. Lazos: i1 abajo a la izquierda, i2 abajo a la derecha, i3
    arriba.
    """
    i1, i2, i3 = _lazos([[5, 0, -4], [0, 10, -8], [0.5, 0, 1]], [-10, 10, 0])
    return {
        'p 1 Ω [W]': i1**2,
        'p 4 Ω [W]': 4.0 * (i1 - i3) ** 2,
        'p 8 Ω [W]': 8.0 * (i2 - i3) ** 2,
        'p 2 Ω [W]': 2.0 * i2**2,
        'metodo': 'io = −i1 e i3 = 0.5io; LTK en los dos lazos inferiores; p = Ri².',
    }


def ganancia_3_61():
    """io/is de la figura 3.105, por lazos con is = 1 A."""
    i1, _, i3 = _lazos([[1, 0, 0], [-180, 200, 0], [150, -150, 50]], [1, 0, 0])
    return i3 / i1


def problema_3_61():
    """Figura 3.105.

    is entra al nodo A; 30 Ω de A a tierra (vo); 20 Ω de A a B; fuente dependiente 5vo con el borne − en B; 10 Ω de B a
    C y 40 Ω de C a tierra (io hacia abajo).
    """
    return {
        'io/is': ganancia_3_61(),
        'metodo': 'i1 = is; LTK en los otros dos lazos con vo = 30(i1 − i2); io = i3.',
    }


def problema_3_62():
    """Figura 3.106 (kΩ y mA).

    100 V (+ arriba), 4 kΩ, 8 kΩ y 2 kΩ arriba, 40 V (+ arriba) a la derecha; entre los lazos, 4 mA hacia arriba y la
    fuente dependiente 2i1 hacia abajo.
    """
    i1, i2, i3 = _lazos([[4, 8, 2], [-1, 1, 0], [-2, 1, -1]], [60, 4, 0])
    return {
        'i1 [mA]': i1,
        'i2 [mA]': i2,
        'i3 [mA]': i3,
        'metodo': 'Un superlazo con los tres lazos: 4 i1 + 8 i2 + 2 i3 = 60, i2 − i1 = 4, i2 − i3 = 2 i1.',
    }


def problema_3_63():
    """Figura 3.107.

    50 V (+S) y 10 Ω hasta T (ix de S a T); del nodo N suben a T una fuente de 3 A y la dependiente vx/4; 2 Ω de N a
    tierra (vx); 5 Ω de T a U y fuente dependiente 4ix (+U) a tierra.
    """
    v = _nodal([('V', 'S', '0', 50.0), ('R', 'S', 'T', 10.0), ('I', 'N', 'T', 3.0), ('F', 'N', 'T', {'N': 0.25}),
                ('R', 'N', '0', 2.0), ('R', 'T', 'U', 5.0),
                ('E', 'U', '0', {'S': 0.4, 'T': -0.4})])  # fmt: skip
    return {
        'vx [V]': v['N'],
        'ix [A]': (50.0 - v['T']) / 10,
        'metodo': 'LCK en N: −vx/2 = 3 + vx/4, vx = −4 V; LCK en T con ix = (50 − vT)/10.',
    }


def problema_3_64():
    """Figura 3.108.

    100 V (+S) y 50 Ω hasta A; 10 Ω de A a B (vo); 10 Ω de A al nodo M (io hacia abajo); fuente dependiente 4io (+B,
    −M); 40 Ω de B a tierra; de M salen 0.2vo a tierra y entran 2 A.
    """
    v = _nodal([('V', 'S', '0', 100.0), ('R', 'S', 'A', 50.0), ('R', 'A', 'B', 10.0), ('R', 'A', 'M', 10.0),
                ('E', 'B', 'M', {'A': 0.4, 'M': -0.4}), ('R', 'B', '0', 40.0),
                ('F', 'M', '0', {'A': 0.2, 'B': -0.2}), ('I', '0', 'M', 2.0)])  # fmt: skip
    return {
        'vo [V]': v['A'] - v['B'],
        'io [A]': (v['A'] - v['M']) / 10,
        'metodo': 'LCK en A y en el supernodo B–M, con io = (vA − vM)/10 y vo = vA − vB.',
    }


def problema_3_65():
    """Figura 3.109.

    cinco lazos. Arriba, 6 V (+ a la derecha) y 3 Ω, luego 4 Ω y 10 V (+ a la derecha), con 2 Ω vertical entre los
    lazos i4 e i5; cuatro resistores de 1 Ω en la fila media; abajo, 5 Ω y 12 V (+ arriba) a la izquierda, 6 Ω y 8 Ω
    verticales, 6 Ω y 9 V (+ abajo) a la derecha. i1, i2, i3 abajo; i4, i5 arriba.
    """
    i = _lazos(
        [[12, -6, 0, -1, 0], [-6, 16, -8, -1, -1], [0, -8, 15, 0, -1], [-1, -1, 0, 7, -2], [0, -1, -1, -2, 8]],
        [12, 0, 9, 6, 10],
    )
    return {**{f'i{k + 1} [A]': x for k, x in enumerate(i)}, 'metodo': 'LTK en los cinco lazos; sistema 5×5.'}


def problema_3_66():
    """Figura 3.110.

    cinco lazos. Arriba, 10 Ω y 10 Ω; verticales superiores 8 Ω + 12 V, 4 Ω + 24 V y 8 Ω + 40 V (todas con + arriba);
    fila media 6 Ω, 2 Ω, 2 Ω, 6 Ω; verticales inferiores 8 Ω + 30 V, 4 Ω, 4 Ω y 8 Ω + 32 V (+ arriba). i1, i2 arriba;
    i3, i4, i5 abajo.
    """
    i = _lazos(
        [[30, -4, -6, -2, 0], [-4, 30, 0, -2, -6], [-6, 0, 18, -4, 0], [-2, -2, -4, 12, -4], [0, -6, 0, -4, 18]],
        [-12, -16, 30, 0, -32],
    )
    return {
        'ecuaciones': '30i1 − 4i2 − 6i3 − 2i4 = −12, −4i1 + 30i2 − 2i4 − 6i5 = −16, −6i1 + 18i3 − 4i4 = 30, '
        '−2i1 − 2i2 − 4i3 + 12i4 − 4i5 = 0, −6i2 − 4i4 + 18i5 = −32',
        **{f'i{k + 1} [A]': x for k, x in enumerate(i)},
        'metodo': 'LTK en los cinco lazos (Ω y V); se resuelve el sistema 5×5.',
    }


# --- Sección 3.6: análisis nodal y de lazo por inspección ---


def problema_3_67():
    """Figura 3.111.

    nodos v1 (fuente dependiente 3Vo que entra desde tierra y 10 Ω a tierra), v2 (5 Ω a tierra) y v3 (4 A que entra);
    4 Ω de v1 a v2, 2 Ω de v2 a v3 (Vo, + en v2) y 2 A de v1 a v3 por arriba.
    """
    G = np.array([[1 / 10 + 1 / 4, -1 / 4, 0], [-1 / 4, 1 / 4 + 1 / 5 + 1 / 2, -1 / 2], [0, -1 / 2, 1 / 2]])
    # La fuente dependiente se pasa a la izquierda: 3Vo = 3(v2 − v3) entra a v1.
    A = G - np.array([[0, 3, -3], [0, 0, 0], [0, 0, 0]])
    v1, v2, v3 = np.linalg.solve(A, [-2.0, 0.0, 6.0])
    return {
        'ecuaciones': '0.35v1 − 0.25v2 = 3Vo − 2, −0.25v1 + 0.95v2 − 0.5v3 = 0, −0.5v2 + 0.5v3 = 6, con Vo = v2 − v3',
        'Vo [V]': float(v2 - v3),
        'metodo': 'G por inspección (diagonal: suma de conductancias; fuera: menos la conductancia común); la fuente '
        'dependiente se escribe como fuente y luego se reemplaza Vo.',
    }


def problema_3_68():
    """Figura 3.112.

    4 A que entra a A; 40 Ω de A a tierra; 3 A de B a A; 10 Ω de A a B; 20 Ω de B a tierra (Vo); 25 Ω de B a C, con
    24 V (+C).
    """
    G = [[1 / 40 + 1 / 10, -1 / 10], [-1 / 10, 1 / 10 + 1 / 20 + 1 / 25]]
    _, vb = np.linalg.solve(G, [4.0 + 3.0, -3.0 + 24.0 / 25])
    return {'Vo [V]': float(vb), 'metodo': 'Nodal por inspección en A y B (la rama 25 Ω–24 V como fuente de Norton).'}


def problema_3_69():
    """Figura 3.113 (kΩ, mS y mA).

    20 mA que entra a v1; 2 kΩ de v1 y de v2 a tierra; 4 kΩ de v1 a v2 y de v2 a v3; 1 kΩ de v1 a v3; 5 mA de v3 a v2;
    10 mA que entra a v3.
    """
    G = [[1 / 2 + 1 / 4 + 1, -1 / 4, -1], [-1 / 4, 1 / 4 + 1 / 2 + 1 / 4, -1 / 4], [-1, -1 / 4, 1 + 1 / 4]]
    v = np.linalg.solve(G, [20.0, 5.0, 5.0])
    return {
        'ecuaciones': '1.75v1 − 0.25v2 − v3 = 20, −0.25v1 + v2 − 0.25v3 = 5, −v1 − 0.25v2 + 1.25v3 = 5 '
        '(conductancias en mS, corrientes en mA)',
        **{f'v{k + 1} [V]': float(x) for k, x in enumerate(v)},
        'metodo': 'G por inspección y vector de fuentes de corriente que entran a cada nodo.',
    }


def problema_3_70():
    """Figura 3.114 (S).

    4 A que entra a V1; 1 S y 2 S de V1 a tierra (ix por el de 2 S); fuente dependiente 4ix de V2 a V1; 5 S de V2 a
    tierra; 2 A que sale de V2.
    """
    v1 = 4.0 / (3.0 - 4.0 * 2.0)  # 3V1 = 4 + 4ix, ix = 2V1
    v2 = (-2.0 - 4.0 * 2.0 * v1) / 5.0  # 5V2 = −2 − 4ix
    return {
        'ecuaciones': '3V1 = 4 + 4ix, 5V2 = −2 − 4ix, con ix = 2V1',
        'V1 [V]': v1,
        'V2 [V]': v2,
        'metodo': 'G diagonal por inspección (no hay conductancia entre V1 y V2); se reemplaza ix.',
    }


def problema_3_71():
    """Figura 3.115.

    10 V (+ arriba) a la izquierda; en la rama central, 5 Ω arriba y 4 Ω abajo; 1 Ω horizontal del centro a la derecha;
    3 Ω arriba a la derecha y 2 Ω con 5 V (+ arriba) abajo a la derecha. Lazos i1 (izquierda), i2 (abajo a la derecha),
    i3 (arriba a la derecha).
    """
    i = _lazos([[9, -4, -5], [-4, 7, -1], [-5, -1, 9]], [10, -5, 0])
    return {
        'ecuaciones': '9i1 − 4i2 − 5i3 = 10, −4i1 + 7i2 − i3 = −5, −5i1 − i2 + 9i3 = 0',
        **{f'i{k + 1} [A]': x for k, x in enumerate(i)},
        'metodo': 'R por inspección y tensiones de fuente de cada lazo.',
    }


def problema_3_72():
    """Figura 3.116.

    5 Ω a la izquierda; arriba, 8 V (+ a la derecha) hasta A y 4 V (+ a la derecha) de A a B; 2 Ω de A y 4 Ω de B a
    tierra; 1 Ω de B a C; 10 V (+ arriba) en C; 4 Ω de A a C por encima. Lazos i1, i2, i3 abajo e i4 arriba.
    """
    R = [[7, -2, 0, 0], [-2, 6, -4, 0], [0, -4, 5, -1], [0, 0, -1, 5]]
    i = _lazos(R, [8, 4, -10, -4])
    return {
        'ecuaciones': '7i1 − 2i2 = 8, −2i1 + 6i2 − 4i3 = 4, −4i2 + 5i3 − i4 = −10, −i3 + 5i4 = −4',
        **{f'i{k + 1} [A]': x for k, x in enumerate(i)},
        'metodo': 'R por inspección: en la diagonal, la suma de resistencias del lazo; fuera, menos la compartida.',
    }


def problema_3_73():
    """Figura 3.117.

    grilla de 2 × 2 lazos. Arriba, 2 Ω y 5 Ω; 6 V (+ arriba) a la izquierda y 4 V (− arriba) a la derecha; 3 Ω vertical
    entre i1 e i2; 4 Ω entre i1 e i3; tres verticales de 1 Ω abajo; en el borde inferior, 2 V (+ a la izquierda) y 3 V
    (+ a la derecha).
    """
    i = _lazos([[9, -3, -4, 0], [-3, 8, 0, 0], [-4, 0, 6, -1], [0, 0, -1, 2]], [6, 4, 2, -3])
    return {
        'ecuaciones': '9i1 − 3i2 − 4i3 = 6, −3i1 + 8i2 = 4, −4i1 + 6i3 − i4 = 2, −i3 + 2i4 = −3',
        **{f'i{k + 1} [A]': x for k, x in enumerate(i)},
        'metodo': 'R por inspección (i2 e i4 no comparten resistor: su borde común es un conductor).',
    }


def ecuaciones_3_74(r, v):
    """Matriz y vector de lazos de la figura 3.118 para valores numéricos: r = {1: R1, …, 8: R8}, v = {1: V1, …}."""
    matriz = [
        [r[1] + r[4] + r[6], -r[4], -r[6], 0],
        [-r[4], r[2] + r[4] + r[5], 0, -r[5]],
        [-r[6], 0, r[6] + r[7] + r[8], -r[8]],
        [0, -r[5], -r[8], r[3] + r[5] + r[8]],
    ]
    return matriz, [v[1], -v[2], v[3], v[2] - v[4]]


def problema_3_74():
    """Figura 3.118, con valores literales.

    lazo i1 con R1, R4, R6 y V1 (+ arriba); i2 con R2, R5, V2 (+ arriba) y R4; i3, abajo, con R6, R8, V3 (+ a la
    izquierda) y R7; i4 con R3, V4 (+ arriba), R8, V2 y R5.
    """
    return {
        'lazo 1': '(R1 + R4 + R6)i1 − R4i2 − R6i3 = V1',
        'lazo 2': '−R4i1 + (R2 + R4 + R5)i2 − R5i4 = −V2',
        'lazo 3': '−R6i1 + (R6 + R7 + R8)i3 − R8i4 = V3',
        'lazo 4': '−R5i2 − R8i3 + (R3 + R5 + R8)i4 = V2 − V4',
        'metodo': 'R por inspección; cada fuente suma si la corriente horaria sale por su borne +.',
    }


# --- Sección 3.8: análisis con PSpice (aquí, ngspice) ---
# Las netlists están en esta carpeta (problema_3_NN.cir); la prueba las ejecuta en ngspice y compara con estos valores,
# calculados por análisis nodal.


def problema_3_75():
    """El circuito del 3.58 en ngspice (problema_3_75.cir), con la referencia en el nodo inferior B."""
    v = _nodal([('R', 'P', 'Q', 30.0), ('R', 'P', '0', 30.0), ('R', 'Q', '0', 30.0), ('R', 'P', 'C', 10.0),
                ('R', 'Q', 'C', 10.0), ('V', 'C', '0', 120.0)])  # fmt: skip
    return {
        'i1 [A]': -v['P'] / 30,
        'i2 [A]': round((v['P'] - v['Q']) / 30, 12),
        'i3 [A]': v['Q'] / 30,
        'metodo': 'Netlist de ngspice (análisis .op); las corrientes de lazo son las de los arcos de 30 Ω.',
    }


def problema_3_76():
    """El circuito del 3.27 en ngspice (problema_3_76.cir); las conductancias pasan a resistencias 1/G."""
    r = problema_3_27()
    return {
        'v1 [V]': r['v1 [V]'],
        'v2 [V]': r['v2 [V]'],
        'v3 [V]': r['v3 [V]'],
        'metodo': 'Netlist de ngspice; la fuente io = 4v2 es una G (fuente de corriente controlada por tensión).',
    }


def problema_3_77():
    """Figura 3.119.

    5 A que entra a V1; 2 Ω de V1 a tierra (ix hacia abajo); 5 Ω de V1 a V2; 1 Ω de V2 a tierra; 2 A que sale de V2;
    fuente dependiente 2ix de V1 a V2 por arriba.
    """
    v = _nodal([('I', '0', 'V1', 5.0), ('R', 'V1', '0', 2.0), ('R', 'V1', 'V2', 5.0), ('R', 'V2', '0', 1.0),
                ('I', 'V2', '0', 2.0), ('F', 'V1', 'V2', {'V1': 1.0})])  # fmt: skip
    return {
        'V1 [V]': v['V1'],
        'V2 [V]': v['V2'],
        'metodo': 'Netlist de ngspice; 2ix = 2(V1/2) es una G de 1 S controlada por V1.',
    }


def problema_3_78():
    """El circuito del 3.20 en ngspice (problema_3_78.cir)."""
    r = problema_3_20()
    return {k: r[k] for k in ('v1 [V]', 'v2 [V]', 'v3 [V]')} | {
        'metodo': 'Netlist de ngspice; 2i = 2(v3/4) es una E de ganancia 0.5 controlada por v3.'
    }


def problema_3_79():
    """El circuito del 3.28 en ngspice (problema_3_79.cir), con la referencia en el nodo central."""
    r = problema_3_28()
    return {k: r[k] for k in ('va [V]', 'vb [V]', 'vc [V]', 'vd [V]')} | {
        'metodo': 'Netlist de ngspice (análisis .op).'
    }


def problema_3_80():
    """Figura 3.120.

    8 A de v4 a v1; 10 Ω de v1 a v2; 12 Ω de v2 a v3; 4 Ω de v2 a tierra; 2 Ω (Io de tierra hacia v4) y 1 Ω de v4 a
    tierra; 20 V (+v3); fuente dependiente 6Io (+v2, −v3) por arriba.
    """
    v = _nodal([('I', 'v4', 'v1', 8.0), ('R', 'v1', 'v2', 10.0), ('R', 'v2', 'v3', 12.0), ('R', 'v2', '0', 4.0),
                ('R', 'v4', '0', 2.0), ('R', 'v4', '0', 1.0), ('V', 'v3', '0', 20.0),
                ('E', 'v2', 'v3', {'v4': -3.0})])  # fmt: skip
    return {
        **{f'v{k} [V]': v[f'v{k}'] for k in range(1, 5)},
        'metodo': 'Netlist de ngspice; 6Io = 6(−v4/2) es una E de ganancia −3 controlada por v4.',
    }


def problema_3_81():
    """El ejemplo 3.4 (figura 3.12) en ngspice (problema_3_81.cir).

    2 Ω de 1 a tierra; 20 V (+1, −2); 10 A que entra a 2; 6 Ω de 2 a 3; 4 Ω de 3 a tierra; 3vx (+3, −4); 1 Ω de 4 a
    tierra; 3 Ω de 1 a 4 (vx, + en 1).
    """
    v = _nodal([('R', '1', '0', 2.0), ('V', '1', '2', 20.0), ('I', '0', '2', 10.0), ('R', '2', '3', 6.0),
                ('R', '3', '0', 4.0), ('E', '3', '4', {'1': 3.0, '4': -3.0}), ('R', '4', '0', 1.0),
                ('R', '1', '4', 3.0)])  # fmt: skip
    return {
        **{f'v{k} [V]': v[str(k)] for k in range(1, 5)},
        'metodo': 'Netlist de ngspice; 3vx es una E de ganancia 3 controlada por v1 − v4.',
    }


ELEMENTOS_3_82 = [
    ('R', '1', '2', 2e3), ('R', '2', '0', 4e3), ('R', '3', '0', 8e3), ('R', '3', '4', 6e3), ('R', '1', '3', 3e3),
    ('V', '4', '0', 100.0, 'VS'), ('I', '0', '1', 4.0), ('V', '5', '0', 0.0, 'VF'),
    ('F', '1', '3', {'i(VF)': 2.0}), ('E', '3', '2', {'1': 3.0, '3': -3.0}),
]  # fmt: skip


def problema_3_82():
    """Red dada por su lista de elementos.

    R1 = 2 kΩ (1–2), R2 = 4 kΩ (2–0), R3 = 8 kΩ (3–0), R4 = 6 kΩ (3–4), R5 = 3 kΩ (1–3), 100 V de 4 a tierra (+4), 4 A
    de tierra al nodo 1, una fuente de corriente de 1 a 3 que vale 2 veces la corriente de una fuente de 0 V puesta
    entre el nodo 5 y tierra, y una fuente de tensión (+3, −2) que vale 3(v1 − v3).
    """
    v = _nodal(ELEMENTOS_3_82)
    return {
        'red': 'R1 de 1 a 2, R2 de 2 a tierra, R3 de 3 a tierra, R4 de 3 a 4, R5 de 1 a 3; 100 V de 4 a tierra; 4 A '
        'que entra a 1; fuente de corriente de 1 a 3 controlada por la corriente del amperímetro de 0 V del nodo '
        '5; fuente de tensión de 3 (+) a 2 (−) controlada por v1 − v3',
        **{f'v{k} [V]': v[str(k)] for k in range(1, 5)},
        'metodo': 'Se dibuja un nodo por número y un elemento por línea; las tensiones, por análisis nodal y ngspice.',
        'nota': 'El nodo 5 sólo toca la fuente de 0 V: su corriente es nula y la fuente controlada F1 no aporta.',
    }


def problema_3_83():
    """Red dada por su lista de elementos.

    20 Ω (1–2), 50 Ω (2–0), 70 Ω (2–3), 30 Ω (3–0), 20 V del nodo 1 a tierra y una fuente de 2 A que saca corriente del
    nodo 2 hacia tierra.
    """
    v2 = (20.0 / 20 - 2.0) / (1 / 20 + 1 / 50 + 1 / (70 + 30))
    return {
        'red': 'fuente de 20 V en el nodo 1; 20 Ω de 1 a 2; del nodo 2 a tierra: 50 Ω, la serie 70 Ω–30 Ω (por el '
        'nodo 3) y la fuente de 2 A',
        'v2 [V]': v2,
        'metodo': 'LCK en el nodo 2 con la serie 70 + 30 Ω; ngspice lo confirma.',
    }


# --- Sección 3.9: aplicaciones (transistores y amplificadores) ---


def problema_3_84():
    """Figura 3.121.

    fuente de 3 mV, 4 kΩ hasta el nodo X (Io de X hacia la fuente), fuente dependiente vo/100 (+X); a la salida, 50Io
    que entra al nodo vo y 20 kΩ a tierra.
    """
    io = 3e-3 / (1e6 / 100 - 4e3)  # vo = 50·Io·20k = 10⁶ Io; Io = (vo/100 − 3 mV)/4k
    return {
        'vo [V]': 1e6 * io,
        'Io [μA]': io * 1e6,
        'metodo': 'Salida: vo = 50Io·20k = 10⁶ Io; entrada: Io = (vo/100 − 3 mV)/4k; se despeja Io.',
    }


def problema_3_85():
    """Amplificador de audio con 9 Ω de resistencia interna que alimenta un altavoz RL."""
    return {
        'RL [Ω]': 9.0,
        'metodo': 'p = V²RL/(9 + RL)² es máxima cuando dp/dRL = 0, es decir RL = 9 Ω.',
        'nota': 'La condición RL = Rth (máxima transferencia de potencia) se demuestra en el capítulo 4.',
    }


def problema_3_86():
    """Figura 3.122.

    30 mV y 1 kΩ hasta la base (I); la base y el emisor se unen en un nodo E con 2 kΩ a tierra; la fuente dependiente
    400I va del colector C al nodo E; 5 kΩ de C a tierra (vo).
    """
    i = 30e-3 / (1e3 + 2e3 * 401)  # 30 mV = 1k·I + 2k·(I + 400I)
    return {'vo [mV]': -400 * i * 5e3 * 1e3, 'metodo': 'LTK de entrada: 30 mV = 1k I + 2k·401 I; vo = −400 I·5k.'}


def problema_3_87():
    """Figura 3.123.

    vs, 2 kΩ y 500 Ω (v1) a la entrada; a la salida, fuente dependiente 60v1 con el borne − arriba, 200 Ω y 400 Ω (vo).
    """
    v1 = 500.0 / 2500.0
    return {'vo/vs': -60.0 * v1 * 400.0 / 600.0, 'metodo': 'Dos divisores: v1 = vs·500/2500; vo = −60v1·400/600.'}


def ganancia_3_88():
    """vo/vs de la figura 3.124, por análisis nodal con vs = 1 V."""
    v = _nodal([('V', 'S', '0', 1.0), ('R', 'S', 'A', 200.0), ('R', 'A', '0', 100.0), ('R', 'A', 'B', 2e3),
                ('E', 'B', '0', {'o': 1e-3}), ('F', 'o', '0', {'A': 40 / 2e3, 'B': -40 / 2e3}),
                ('R', 'o', '0', 10e3)])  # fmt: skip
    return v['o']


def problema_3_88():
    """Figura 3.124.

    vs, 200 Ω hasta A; 100 Ω de A a tierra; 2 kΩ de A a B (Io); fuente dependiente vo/1000 (+B); a la salida, 40Io que
    sale del nodo vo hacia tierra y 10 kΩ.
    """
    return {
        'vo/vs': ganancia_3_88(),
        'metodo': 'LCK en A y en la salida, con Io = (vA − vo/1000)/2k y vo = −40Io·10k.',
    }


def problema_3_89():
    """Figura 3.125.

    3 V y una pila de 0.7 V en serie (se suman) con 100 kΩ hasta la base; emisor a tierra; el colector cierra por una
    pila de 15 V (+ del lado del colector) y 1 kΩ. β = 100, VBE = 0.7 V.
    """
    ib = (3.0 + 0.7 - 0.7) / 100e3
    return {
        'IB [μA]': ib * 1e6,
        'VCE [V]': 15.0 - 1e3 * 100 * ib,
        'metodo': 'LTK base–emisor: IB = (3 + 0.7 − VBE)/100k; LTK colector–emisor: VCE = 15 − 1k·βIB.',
    }


def problema_3_90():
    """Figura 3.126.

    vs y 10 kΩ hasta la base; colector por 1 kΩ a 18 V; emisor por 500 Ω a tierra con vo = 4 V. β = 150, VBE = 0.7 V.
    """
    ie = 4.0 / 500.0
    ib = ie / 151
    return {'vs [V]': 10e3 * ib + 0.7 + 4.0, 'metodo': 'IE = vo/500, IB = IE/(1 + β); LTK de entrada.'}


def problema_3_91():
    """Figura 3.127.

    3 V y 6 kΩ hasta la base, 2 kΩ de la base a tierra; colector por 5 kΩ a 9 V; emisor por 400 Ω a tierra (vo). β =
    200, VBE = 0.7 V.
    """
    vth, rth = 3.0 * 2 / 8, 6e3 * 2e3 / 8e3
    ib = (vth - 0.7) / (rth + 201 * 400)
    vo = 201 * ib * 400
    return {
        'IB [μA]': ib * 1e6,
        'VCE [V]': 9.0 - 5e3 * 200 * ib - vo,
        'vo [V]': vo,
        'metodo': 'Thevenin de la base (0.75 V, 1.5 kΩ); LTK de entrada con IE = 201 IB; LTK colector–emisor.',
        'nota': 'La pila de 3 V no tiene polaridad marcada: se toma su borne + arriba, como la de 9 V.',
    }


def problema_3_92():
    """Figura 3.128.

    12 V y 5 kΩ hasta el colector (VC); 10 kΩ del colector a la base; emisor por 4 kΩ a tierra. β = 100, VBE = 0.7 V.
    """
    ib = (12.0 - 0.7) / (5e3 * 101 + 10e3 + 4e3 * 101)  # por el 5 kΩ circulan IC + IB = 101 IB
    return {
        'IB [μA]': ib * 1e6,
        'VC [V]': 12.0 - 5e3 * 101 * ib,
        'metodo': 'LTK 12 V → 5 kΩ → 10 kΩ → base–emisor → 4 kΩ, con 101 IB en el 5 kΩ y en el 4 kΩ.',
    }


# --- Problemas de mayor extensión ---


def problema_3_93():
    """El circuito del ejemplo 3.11 (figura 3.34), resuelto a mano.

    24 V (+S) y 4 Ω hasta A; 2 Ω de A a tierra (i1); de A a B, 2 Ω en serie con la fuente dependiente 3vo (+ del lado
    de B) y, por arriba, 1 Ω; de B a tierra, 8 Ω (i2) y 4 Ω (i3, vo = vB).
    """
    # Con vX = vB − 3vo = −2vB, la rama 2 Ω lleva (vA + 2vB)/2 de A a B.
    G = [[1 / 4 + 1 / 2 + 1 / 2 + 1, 1 - 1], [-1 - 1 / 2, 1 + 1 / 8 + 1 / 4 - 1]]
    va, vb = np.linalg.solve(G, [6.0, 0.0])
    return {
        'i1 [A]': float(va / 2),
        'i2 [A]': float(vb / 8),
        'i3 [A]': float(vb / 4),
        'metodo': 'Nodos A y B: (vA − 24)/4 + vA/2 + (vA + 2vB)/2 + (vA − vB) = 0 y '
        '(vB − vA) + vB/8 + vB/4 − (vA + 2vB)/2 = 0.',
        'nota': 'Se toma el ejercicio 3.11 como el ejemplo 3.11, que el libro resuelve con PSpice; el problema 3.11 '
        'ya se resolvió a mano más arriba.',
    }
