"""Soluciones de los problemas de fin de capítulo del capítulo 4, «Teoremas de circuitos».

Cada función problema_4_N() resuelve un problema y devuelve un dict con las magnitudes pedidas (la unidad va en la
clave, entre corchetes), más 'metodo' y, si corresponde, 'nota'. Los circuitos se describen por sus nodos: 0 es la
referencia, «X(+a, −b)» indica la polaridad marcada de una fuente de tensión y «a→b» una fuente de corriente cuya
flecha va del nodo a al nodo b (la corriente sale de a y entra a b).

Los circuitos se escriben como listas de elementos que resuelve _nodal (análisis nodal en forma matricial, con una
ecuación más por cada fuente de tensión). Sobre esa base:

- _superposicion resuelve el circuito una vez por cada fuente independiente, con las demás apagadas (las de tensión
  en cortocircuito, las de corriente abiertas) y las dependientes siempre presentes;
- _thevenin da la tensión de circuito abierto entre dos terminales y la resistencia de Thevenin, que mide
  inyectando 1 A entre ellos con todas las fuentes encendidas: por linealidad, el aumento de la tensión es R_Th. Así
  se aplica también con fuentes dependientes. La corriente de Norton es I_N = V_Th/R_Th y sale por el terminal a.
"""

import numpy as np

TITULO = 'Teoremas de circuitos'
ARCHIVO = 'cap04-teoremas-de-circuitos'
SECCIONES = {
    '4.2': range(1, 8),
    '4.3': range(8, 20),
    '4.4': range(20, 33),
    '4.5 y 4.6': range(33, 66),
    '4.8': range(66, 76),
    '4.9': range(76, 82),
    '4.10': range(82, 93),
    'Mayor extensión': range(93, 99),
}
PROBLEMAS = range(1, 99)


def _par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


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

    - 'R': resistor de valor ohm entre a y b;
    - 'V': fuente de tensión con v_a − v_b = valor; su corriente, de a a b por dentro de la fuente, se devuelve como
      'i(nombre)' (sin nombre se llama V0, V1, … por orden). Una fuente de 0 V sirve de amperímetro;
    - 'I': fuente de corriente de valor A que sale del nodo a y entra al nodo b;
    - 'E': fuente de tensión dependiente, v_a − v_b = Σ ganancia·x con valor = {x: ganancia};
    - 'F': fuente de corriente dependiente a→b de valor Σ ganancia·x.

    Las variables de control x son nombres de nodo (su tensión) o 'i(nombre)' de una fuente de tensión. Se escribe la
    LCK (corrientes que salen) en cada nodo más una ecuación por fuente de tensión, y se resuelve el sistema.
    """
    indice, fila_fuente = _incognitas(elementos, referencia)
    A = np.zeros((len(indice), len(indice)))
    z = np.zeros(len(indice) + 1)  # la última posición recoge las inyecciones en la referencia y se descarta

    def sumar(fila, col, valor):
        if fila is not None and col is not None:
            A[fila, col] += valor

    for tipo, a, b, valor, *_ in elementos:
        ia, ib = indice.get(a), indice.get(b)
        if tipo == 'R':
            g = 1.0 / valor
            sumar(ia, ia, g)
            sumar(ib, ib, g)
            sumar(ia, ib, -g)
            sumar(ib, ia, -g)
        elif tipo == 'I':
            z[-1 if ia is None else ia] -= valor
            z[-1 if ib is None else ib] += valor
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
    x = np.linalg.solve(A, z[:-1])
    return {referencia: 0.0, **{n: float(x[k]) for n, k in indice.items()}}


def _superposicion(elementos, salida):
    """Aporte de cada fuente independiente a la magnitud salida(v), con las demás apagadas.

    Devuelve [(rótulo, aporte)], en el orden de las fuentes; el rótulo es el nombre de la fuente (quinto campo de la
    tupla). Las fuentes de 0 V (amperímetros) no aportan y no se listan.
    """
    aportes = []
    for k, (tipo, *_, valor) in enumerate(e[:4] for e in elementos):
        if tipo not in 'VI' or valor == 0:
            continue
        sola = [e if j == k or e[0] not in 'VI' else (*e[:3], 0.0, *e[4:]) for j, e in enumerate(elementos)]
        aportes.append((elementos[k][4], salida(_nodal(sola))))
    return aportes


def _con_aportes(nombre, unidad, aportes, escala=1.0):
    """Resultado de una superposición: el total y el aporte de cada fuente, en la unidad dada."""
    resultado = {f'{nombre} [{unidad}]': sum(a for _, a in aportes) * escala}
    resultado.update({f'{nombre} por {rotulo} [{unidad}]': a * escala for rotulo, a in aportes})
    return resultado


def _thevenin(elementos, a, b='0'):
    """(V_Th, R_Th) entre los terminales a y b: tensión de circuito abierto y aumento de v_ab al inyectar 1 A en a."""
    v0 = _nodal(elementos)
    v1 = _nodal([*elementos, ('I', b, a, 1.0)])
    vth = v0[a] - v0[b]
    return vth, (v1[a] - v1[b]) - vth


def _equivalentes(vth, rth, escala_r=1.0, unidad_r='Ω', unidad_i='A', escala_i=1.0, thevenin=True, norton=True):
    """Claves de respuesta de los equivalentes de Thevenin y Norton."""
    resultado = {}
    if thevenin:
        resultado.update({'VTh [V]': vth, f'RTh [{unidad_r}]': rth * escala_r})
    if norton:
        resultado.update({f'IN [{unidad_i}]': vth / rth * escala_i, f'RN [{unidad_r}]': rth * escala_r})
    return resultado


# --- Sección 4.2: propiedad de linealidad ---


def circuito_4_1(vs=1.0):
    """Figura 4.69: vs(+a); 1 Ω a–b; 8 Ω b–0; 5 Ω b–c; 3 Ω c–0, con io hacia abajo por el 3 Ω."""
    return [('V', 'a', '0', vs, 'vs'), ('R', 'a', 'b', 1.0), ('R', 'b', '0', 8.0), ('R', 'b', 'c', 5.0),
            ('R', 'c', '0', 3.0)]  # fmt: skip


def problema_4_1():
    """Escalera de la figura 4.69 alimentada con 1 V y luego con 10 V.

    Planteo: se resuelve con 1 V y, por linealidad, la respuesta a 10 V es diez veces mayor.
    """
    io = _nodal(circuito_4_1(1.0))['c'] / 3.0
    return {
        'io con 1 V [A]': io,
        'io con 10 V [A]': 10 * io,
        'metodo': 'Reducción serie-paralelo con 1 V (Req = 1 + 8∥8 = 5 Ω) y linealidad: io crece con la fuente.',
    }


def circuito_4_2(i=1.0):
    """Figura 4.70: fuente i 0→a; 8 Ω a–0; 5 Ω a–b; 6 Ω b–0; 4 Ω b–c; 2 Ω c–0 (vo)."""
    return [('I', '0', 'a', i, 'is'), ('R', 'a', '0', 8.0), ('R', 'a', 'b', 5.0), ('R', 'b', '0', 6.0),
            ('R', 'b', 'c', 4.0), ('R', 'c', '0', 2.0)]  # fmt: skip


def problema_4_2():
    """Red en escalera de la figura 4.70 alimentada por una fuente de corriente de 1 A y luego de 1 µA."""
    vo = _nodal(circuito_4_2(1.0))['c']
    return {
        'vo con 1 A [V]': vo,
        'vo con 1 µA [µV]': vo,
        'metodo': 'Divisores de corriente en la escalera con 1 A; por linealidad, 1 µA da una tensión un millón de '
        'veces menor.',
    }


def circuito_4_3(vs=1.0, r=1.0):
    """Figura 4.71: vs(+a); resistores iguales r: a–d (arriba), a–b, b–0, b–d y d–0 (vo, io hacia abajo)."""
    return [('V', 'a', '0', vs, 'vs'), ('R', 'a', 'd', r), ('R', 'a', 'b', r), ('R', 'b', '0', r),
            ('R', 'b', 'd', r), ('R', 'd', '0', r)]  # fmt: skip


def problema_4_3():
    """Puente de cinco resistores iguales de la figura 4.71: vs = 1 V, vs = 10 V y luego resistores de 10 Ω.

    Planteo: análisis nodal con vs = 1 V; la linealidad escala vo e io con vs. Si todos los resistores se multiplican
    por 10, las tensiones no cambian (sólo dependen de cocientes de resistencias) y las corrientes se dividen por 10.
    """
    v = _nodal(circuito_4_3(1.0))
    vo, io = v['d'], v['d'] / 1.0
    return {
        'a) vo [V]': vo,
        'a) io [A]': io,
        'b) vo [V]': 10 * vo,
        'b) io [A]': 10 * io,
        'c) vo [V]': 10 * vo,
        'c) io [A]': io,
        'metodo': 'Análisis nodal en b y d con vs = 1 V; luego linealidad y escalado de las resistencias.',
    }


def problema_4_4():
    """Figura 4.72: fuente de 9 A que entra al nodo b; 4 Ω b–0; 2 Ω b–a; en a, 6 Ω (io hacia abajo) y 3 Ω a tierra.

    Planteo (linealidad): se supone io = 1 A y se recorre la red hacia la fuente; la corriente de fuente necesaria
    resulta Is; la respuesta real es io = 9/Is.
    """
    io_sup = 1.0
    va = 6.0 * io_sup
    i_2 = io_sup + va / 3.0  # corriente por el 2 Ω, hacia a
    vb = va + 2.0 * i_2
    i_s = i_2 + vb / 4.0
    return {
        'io [A]': 9.0 / i_s * io_sup,
        'metodo': f'Se supone io = 1 A: se requiere una fuente de {i_s:g} A; por linealidad io = 9/{i_s:g}.',
    }


def problema_4_5():
    """Figura 4.73: 15 V(+a); 2 Ω a–b; 6 Ω b–0; 3 Ω b–c; 6 Ω c–0 (vo); 2 Ω c–d; 4 Ω d–0.

    Planteo (linealidad): con vo = 1 V se calculan las corrientes desde la derecha hasta la fuente.
    """
    vo = 1.0
    i_cd = vo / (2.0 + 4.0)
    i_bc = vo / 6.0 + i_cd
    vb = vo + 3.0 * i_bc
    i_ab = vb / 6.0 + i_bc
    vs = vb + 2.0 * i_ab
    return {
        'vo [V]': 15.0 / vs * vo,
        'metodo': f'Con vo = 1 V la fuente debería valer {vs:.4g} V; por linealidad vo = 15/{vs:.4g}.',
    }


def problema_4_6():
    """Circuito lineal sin fuentes internas: el primer experimento (12 V → 4 V) fija Vo = Vs/3.

    En la tabla del libro el encabezado de la tercera columna repite «Vs»; es la salida Vo.
    """
    k = 4.0 / 12.0
    return {
        'experimento 2: Vs [V]': 16.0 / k,
        'experimento 3: Vo [V]': 1.0 * k,
        'experimento 4: Vs [V]': -2.0 / k,
        'metodo': 'Linealidad: Vo = k·Vs con k = 4/12 = 1/3.',
        'nota': 'El encabezado de la tabla repite Vs en la columna de salida; se lee como Vo.',
    }


def problema_4_7():
    """Figura 4.75: 4 V(+a); 1 Ω a–b; 3 Ω b–0; 4 Ω b–c; 2 Ω c–0 (Vo).

    Planteo (linealidad): con Vo = 1 V se obtiene la tensión de fuente necesaria y se escala.
    """
    vo = 1.0
    i_c = vo / 2.0
    vb = vo + 4.0 * i_c
    i_1 = vb / 3.0 + i_c
    vs = vb + 1.0 * i_1
    return {
        'Vo [V]': 4.0 / vs * vo,
        'metodo': f'Con Vo = 1 V la fuente debería valer {vs:g} V; por linealidad Vo = 4/{vs:g}.',
    }


# --- Sección 4.3: superposición ---


def circuito_4_8():
    """Figura 4.76: nodo Vo con 4 Ω + 5 Ω en serie a tierra, 3 Ω hacia 9 V(+m) y 1 Ω hacia 3 V(+r)."""
    return [('R', 'vo', 'l', 4.0), ('R', 'l', '0', 5.0), ('R', 'vo', 'm', 3.0), ('V', 'm', '0', 9.0, '9 V'),
            ('R', 'vo', 'r', 1.0), ('V', 'r', '0', 3.0, '3 V')]  # fmt: skip


def problema_4_8():
    """Nodo Vo de la figura 4.76 alimentado por dos fuentes de tensión a través de 3 Ω y 1 Ω."""
    return {
        **_con_aportes('Vo', 'V', _superposicion(circuito_4_8(), lambda v: v['vo'])),
        'metodo': 'Superposición: cada fuente sola ve un divisor de tensión hacia el nodo Vo.',
    }


def circuito_4_9():
    """Figura 4.77: 6 A 0→T; dos 2 Ω en paralelo T–m; 1 Ω m–0 (vo); 4 Ω T–r; 18 V(+r)."""
    return [('I', '0', 't', 6.0, '6 A'), ('R', 't', 'm', 2.0), ('R', 't', 'm', 2.0), ('R', 'm', '0', 1.0),
            ('R', 't', 'r', 4.0), ('V', 'r', '0', 18.0, '18 V')]  # fmt: skip


def problema_4_9():
    """Fuente de 6 A y de 18 V en la figura 4.77; vo sobre el 1 Ω."""
    return {
        **_con_aportes('vo', 'V', _superposicion(circuito_4_9(), lambda v: v['m'])),
        'metodo': 'Superposición: divisor de corriente para la fuente de 6 A y divisor de tensión para la de 18 V.',
    }


def circuito_4_10():
    """Figura 4.78: 4 V(+p); 10 Ω p–x; fuente dependiente v_x − v_a = 3Vab; 2 A 0→a; b es la referencia."""
    return [('V', 'p', '0', 4.0, '4 V'), ('R', 'p', 'x', 10.0), ('E', 'x', 'a', {'a': 3.0}),
            ('I', '0', 'a', 2.0, '2 A')]  # fmt: skip


def problema_4_10():
    """Tensión Vab de la figura 4.78, con la fuente dependiente presente en los dos subcircuitos."""
    return {
        **_con_aportes('Vab', 'V', _superposicion(circuito_4_10(), lambda v: v['a'])),
        'metodo': 'Superposición con la fuente dependiente activa; en cada caso, LTK en la única malla: '
        'Vab = vx − 3Vab.',
    }


def circuito_4_11():
    """Figura 4.79: 6 A 0→L; 40 Ω L–0; 10 Ω L–M (io); fuente 4io 0→M; 20 Ω M–R; 30 V(+0, −R)."""
    return [('I', '0', 'l', 6.0, '6 A'), ('R', 'l', '0', 40.0), ('V', 'l', 'l2', 0.0, 'io'),
            ('R', 'l2', 'm', 10.0), ('F', '0', 'm', {'i(io)': 4.0}), ('R', 'm', 'r', 20.0),
            ('V', '0', 'r', 30.0, '30 V')]  # fmt: skip


def problema_4_11():
    """Corriente io y tensión vo del 10 Ω de la figura 4.79 (vo con + del lado de la fuente de 6 A)."""
    aportes_io = _superposicion(circuito_4_11(), lambda v: v['i(io)'])
    aportes_vo = _superposicion(circuito_4_11(), lambda v: v['l'] - v['m'])
    return {
        **_con_aportes('io', 'A', aportes_io),
        **_con_aportes('vo', 'V', aportes_vo),
        'metodo': 'Superposición con la fuente dependiente activa: análisis nodal en L y M para cada fuente.',
    }


def circuito_4_12():
    """Figura 4.80: 12 V(+A); 6 Ω A–B; 3 Ω B–0; 5 Ω B–C (vo); 12 Ω C–0; 4 Ω C–D; 19 V(+D); 2 A C→B."""
    return [('V', 'a', '0', 12.0, '12 V'), ('R', 'a', 'b', 6.0), ('R', 'b', '0', 3.0), ('R', 'b', 'c', 5.0),
            ('R', 'c', '0', 12.0), ('R', 'c', 'd', 4.0), ('V', 'd', '0', 19.0, '19 V'),
            ('I', 'c', 'b', 2.0, '2 A')]  # fmt: skip


def problema_4_12():
    """Tensión vo del 5 Ω de la figura 4.80 (+ en el nodo B, el del 3 Ω)."""
    return {
        **_con_aportes('vo', 'V', _superposicion(circuito_4_12(), lambda v: v['b'] - v['c'])),
        'metodo': 'Superposición: análisis nodal en B y C con una fuente por vez.',
    }


def circuito_4_13():
    """Figura 4.81: 2 A 0→N; 10 Ω N–0; 4 A N→R; 8 Ω N–P; 12 V(+P, −R); 5 Ω R–0 (vo)."""
    return [('I', '0', 'n', 2.0, '2 A'), ('R', 'n', '0', 10.0), ('I', 'n', 'r', 4.0, '4 A'), ('R', 'n', 'p', 8.0),
            ('V', 'p', 'r', 12.0, '12 V'), ('R', 'r', '0', 5.0)]  # fmt: skip


def problema_4_13():
    """Tensión vo sobre el 5 Ω de la figura 4.81."""
    return {
        **_con_aportes('vo', 'V', _superposicion(circuito_4_13(), lambda v: v['r'])),
        'metodo': 'Superposición: las fuentes de corriente reparten su corriente entre 10 Ω y 8 Ω + 5 Ω; la de 12 V '
        've el divisor 5/(5 + 8 + 10).',
    }


def circuito_4_14():
    """Figura 4.82: 20 V(+L); 6 Ω L–R; 2 A R→L; 4 Ω L–M; 1 A 0→M; 2 Ω M–R; 3 Ω R–0 (vo)."""
    return [('V', 'l', '0', 20.0, '20 V'), ('R', 'l', 'r', 6.0), ('I', 'r', 'l', 2.0, '2 A'), ('R', 'l', 'm', 4.0),
            ('I', '0', 'm', 1.0, '1 A'), ('R', 'm', 'r', 2.0), ('R', 'r', '0', 3.0)]  # fmt: skip


def problema_4_14():
    """Tensión vo sobre el 3 Ω de la figura 4.82."""
    return {
        **_con_aportes('vo', 'V', _superposicion(circuito_4_14(), lambda v: v['r'])),
        'metodo': 'Superposición: análisis nodal en M y R con una fuente por vez.',
    }


def circuito_4_15():
    """Figura 4.83 (referencia abajo): 20 V(+T, −p); 2 Ω p–0; 1 Ω T–m; 2 A T→m; 3 Ω m–0; 4 Ω T–q; 16 V(+0, −q)."""
    return [('V', 't', 'p', 20.0, '20 V'), ('R', 'p', '0', 2.0), ('R', 't', 'm', 1.0), ('I', 't', 'm', 2.0, '2 A'),
            ('R', 'm', '0', 3.0), ('R', 't', 'q', 4.0), ('V', '0', 'q', 16.0, '16 V')]  # fmt: skip


def problema_4_15():
    """Corriente i hacia abajo por el 3 Ω de la figura 4.83 y potencia que recibe ese resistor."""
    resultado = _con_aportes('i', 'A', _superposicion(circuito_4_15(), lambda v: v['m'] / 3.0))
    resultado['p 3 Ω [W]'] = 3.0 * resultado['i [A]'] ** 2
    return {
        **resultado,
        'metodo': 'Superposición para i; la potencia se calcula con la corriente total (p = 3i²), porque no se '
        'superpone.',
    }


def circuito_4_16():
    """Figura 4.84: 12 V(+a); 4 Ω a–b (io); 10 Ω b–0; 3 Ω b–c; 4 A c→b; 2 Ω c–d; 5 Ω d–0; 2 A 0→d."""
    return [('V', 'a', '0', 12.0, '12 V'), ('V', 'a', 'a2', 0.0, 'io'), ('R', 'a2', 'b', 4.0), ('R', 'b', '0', 10.0),
            ('R', 'b', 'c', 3.0), ('I', 'c', 'b', 4.0, '4 A'), ('R', 'c', 'd', 2.0), ('R', 'd', '0', 5.0),
            ('I', '0', 'd', 2.0, '2 A')]  # fmt: skip


def problema_4_16():
    """Corriente io que sale de la fuente de 12 V por el 4 Ω en la figura 4.84."""
    return {
        **_con_aportes('io', 'A', _superposicion(circuito_4_16(), lambda v: v['i(io)'])),
        'metodo': 'Superposición: análisis nodal en b, c y d con una fuente por vez.',
    }


def circuito_4_17():
    """Figura 4.85: 90 V(+a); 30 Ω a–b; 60 Ω b–0; 10 Ω b–c (vx); 6 A 0→c; 30 Ω c–0; 20 Ω c–e; 40 V(+e)."""
    return [('V', 'a', '0', 90.0, '90 V'), ('R', 'a', 'b', 30.0), ('R', 'b', '0', 60.0), ('R', 'b', 'c', 10.0),
            ('I', '0', 'c', 6.0, '6 A'), ('R', 'c', '0', 30.0), ('R', 'c', 'e', 20.0),
            ('V', 'e', '0', 40.0, '40 V')]  # fmt: skip


def problema_4_17():
    """Tensión vx del 10 Ω de la figura 4.85 (+ del lado del 60 Ω)."""
    return {
        **_con_aportes('vx', 'V', _superposicion(circuito_4_17(), lambda v: v['b'] - v['c'])),
        'metodo': 'Superposición: análisis nodal en b y c con una fuente por vez.',
    }


def circuito_4_18():
    """Figura 4.86: 10 V(+a); 2 Ω a–b; 2 A 0→b; 1 Ω b–c; fuente 0.5Vo b→c; 4 Ω c–0 (Vo)."""
    return [('V', 'a', '0', 10.0, '10 V'), ('R', 'a', 'b', 2.0), ('I', '0', 'b', 2.0, '2 A'), ('R', 'b', 'c', 1.0),
            ('F', 'b', 'c', {'c': 0.5}), ('R', 'c', '0', 4.0)]  # fmt: skip


def problema_4_18():
    """Tensión Vo sobre el 4 Ω de la figura 4.86, con una fuente de corriente controlada por Vo."""
    return {
        **_con_aportes('Vo', 'V', _superposicion(circuito_4_18(), lambda v: v['c'])),
        'metodo': 'Superposición con la fuente dependiente activa: análisis nodal en b y c para cada fuente.',
    }


def circuito_4_19():
    """Figura 4.87 (referencia BL): 2 Ω T–BL (ix); 6 A BL→T; 4 A BR→T; 8 Ω T–BR (vx); fuente 4ix (+BR, −BL)."""
    return [('V', 't', 't2', 0.0, 'ix'), ('R', 't2', '0', 2.0), ('I', '0', 't', 6.0, '6 A'),
            ('I', 'br', 't', 4.0, '4 A'), ('R', 't', 'br', 8.0), ('E', 'br', '0', {'i(ix)': 4.0})]  # fmt: skip


def problema_4_19():
    """Tensión vx del 8 Ω de la figura 4.87; la fuente dependiente 4ix une los dos nodos inferiores."""
    return {
        **_con_aportes('vx', 'V', _superposicion(circuito_4_19(), lambda v: v['t'] - v['br'])),
        'metodo': 'Superposición con la fuente dependiente activa: LCK en el nodo superior, con vBR = 4ix.',
    }


# --- Sección 4.4: transformación de fuente ---


def problema_4_20():
    """Figura 4.88: 3 A que entra al nodo T; 10 Ω T–0; y dos ramas T–0 de 20 Ω + 12 V y de 40 Ω + 16 V.

    Planteo: cada rama de fuente de tensión en serie pasa a fuente de corriente en paralelo (12/20 A, 16/40 A); las
    tres fuentes de corriente se suman y los tres resistores quedan en paralelo; al final se vuelve a una fuente de
    tensión en serie.
    """
    i_total = 3.0 + 12.0 / 20.0 + 16.0 / 40.0
    r = _par(10.0, 20.0, 40.0)
    return {
        'Vs [V]': i_total * r,
        'R [Ω]': r,
        'metodo': f'Fuentes de corriente en paralelo: {i_total:g} A con 10∥20∥40 Ω; de nuevo a fuente de tensión.',
    }


def problema_4_21():
    """Figura 4.89: 12 V(+a); 6 Ω a–b (io); 3 Ω b–0 (vo); 2 A que entra a b."""
    i_total = 12.0 / 6.0 + 2.0
    vo = i_total * _par(6.0, 3.0)
    return {
        'vo [V]': vo,
        'io [A]': (12.0 - vo) / 6.0,
        'metodo': '12 V con 6 Ω pasa a 2 A ∥ 6 Ω; 4 A en 6∥3 = 2 Ω dan vo; io vuelve al circuito original.',
    }


def problema_4_22():
    """Figura 4.90: 2 A que sale de T hacia tierra; 5 Ω T–0; 5 Ω T–M; 4 Ω M–0 (i hacia abajo); 10 Ω M–R; 20 V(+R)."""
    # 2 A ∥ 5 Ω → −10 V en serie con 5 Ω; con el otro 5 Ω: −10 V en serie con 10 Ω → −1 A ∥ 10 Ω.
    # 20 V en serie con 10 Ω → 2 A ∥ 10 Ω. En M: (−1 + 2) A sobre 10∥10∥4.
    vm = (-1.0 + 2.0) * _par(10.0, 10.0, 4.0)
    return {
        'i [A]': vm / 4.0,
        'metodo': 'Rama izquierda: −10 V con 10 Ω → −1 A ∥ 10 Ω; rama derecha: 2 A ∥ 10 Ω; 1 A sobre 10∥10∥4.',
    }


def problema_4_23():
    """Figura 4.91: 3 A que entra a L; 10 Ω L–0; 8 Ω L–M; 6 Ω M–0; 3 Ω M–R; 15 V(+R)."""
    # 3 A ∥ 10 Ω → 30 V con 10 Ω; en serie con 8 Ω: 30 V con 18 Ω. 15 V con 3 Ω → 5 A ∥ 3 Ω.
    vm = (30.0 / 18.0 + 5.0) / (1.0 / 18.0 + 1.0 / 6.0 + 1.0 / 3.0)
    i8 = (30.0 - vm) / 18.0
    return {
        'i 8 Ω [A]': i8,
        'p 8 Ω [W]': 8.0 * i8**2,
        'metodo': '3 A ∥ 10 Ω → 30 V con 10 Ω (18 Ω con el de 8 Ω); 15 V con 3 Ω → 5 A ∥ 3 Ω; LCK en M.',
    }


def circuito_4_24():
    """Figura 4.92: 40 V(+a); 8 Ω a–b (Vx); 10 Ω b–c; 3 A b→c; 10 Ω c–0; fuente 2Vx que entra a c."""
    return [('V', 'a', '0', 40.0), ('R', 'a', 'b', 8.0), ('R', 'b', 'c', 10.0), ('I', 'b', 'c', 3.0),
            ('R', 'c', '0', 10.0), ('F', '0', 'c', {'a': 2.0, 'b': -2.0})]  # fmt: skip


def problema_4_24():
    """Tensión Vx del 8 Ω de la figura 4.92 (el enunciado no nombra la tensión; Vx es la única rotulada)."""
    v = _nodal(circuito_4_24())
    return {
        'Vx [V]': v['a'] - v['b'],
        'v 10 Ω vertical [V]': v['c'],
        'metodo': '40 V con 8 Ω → 5 A ∥ 8 Ω; 3 A ∥ 10 Ω (rama b–c) → 30 V con 10 Ω; LCK en b y c con Vx = 40 − vb.',
        'nota': 'El enunciado pide «la tensión» sin nombrarla; se da Vx, la única rotulada, y la tensión del 10 Ω '
        'vertical.',
    }


def circuito_4_25():
    """Figura 4.93: 3 A TL→BL; 4 Ω TL–BL; 2 A TL→TR; 9 Ω TL–TR; 5 Ω TR–BR; 6 A TR→BR; 2 Ω BL–x (vo); 30 V(+x, −BR)."""
    return [('I', 'tl', 'bl', 3.0), ('R', 'tl', 'bl', 4.0), ('I', 'tl', 'tr', 2.0), ('R', 'tl', 'tr', 9.0),
            ('R', 'tr', '0', 5.0), ('I', 'tr', '0', 6.0), ('R', 'bl', 'x', 2.0), ('V', 'x', '0', 30.0)]  # fmt: skip


def problema_4_25():
    """Tensión vo del 2 Ω de la figura 4.93 (+ del lado del 4 Ω); el circuito es un único lazo de ramas."""
    # Cada fuente de corriente con su resistor en paralelo pasa a fuente de tensión en serie: 2 A ∥ 9 Ω → 18 V,
    # 6 A ∥ 5 Ω → 30 V, 3 A ∥ 4 Ω → 12 V. Queda un lazo TL → TR → BR → x → BL → TL de 9 + 5 + 2 + 4 = 20 Ω; con i
    # en ese sentido, las caídas son 9i − 18, 5i − 30, −30 (la fuente de 30 V), 2i y 4i + 12, y suman cero.
    i = (18.0 + 30.0 + 30.0 - 12.0) / (9.0 + 5.0 + 2.0 + 4.0)
    return {
        'vo [V]': -2.0 * i,
        'metodo': 'Las tres fuentes de corriente con su resistor en paralelo pasan a fuentes de tensión en serie; '
        'queda un lazo de 20 Ω.',
    }


def problema_4_26():
    """Figura 4.94: 6 A que entra a L; 2 Ω L–0; 5 Ω L–M; 3 A L→M; 4 Ω M–R (io); 20 V(+R)."""
    # 6 A ∥ 2 Ω → 12 V con 2 Ω; 3 A ∥ 5 Ω → 15 V con 5 Ω (con el + hacia M). Un solo lazo con 2 + 5 + 4 Ω.
    io = (12.0 + 15.0 - 20.0) / (2.0 + 5.0 + 4.0)
    return {
        'io [A]': io,
        'metodo': '6 A ∥ 2 Ω → 12 V con 2 Ω; 3 A ∥ 5 Ω → 15 V con 5 Ω; LTK en el lazo que queda con la de 20 V.',
    }


def problema_4_27():
    """Figura 4.95: 50 V(+p); 10 Ω p–a; 40 Ω a–0; 12 Ω a–b (vx); 8 A que entra a b; 20 Ω b–q; 40 V(+q)."""
    # Izquierda: 50 V con 10 Ω → 5 A ∥ 10 Ω; con 40 Ω en paralelo: 5 A ∥ 8 Ω → 40 V con 8 Ω.
    # Derecha: 40 V con 20 Ω → 2 A ∥ 20 Ω; con 8 A: 10 A ∥ 20 Ω → 200 V con 20 Ω.
    i = (40.0 - 200.0) / (8.0 + 12.0 + 20.0)
    return {
        'vx [V]': 12.0 * i,
        'metodo': 'Izquierda: 40 V con 8 Ω; derecha: 10 A ∥ 20 Ω → 200 V con 20 Ω; lazo único de 40 Ω.',
    }


def circuito_4_28():
    """Figura 4.96: 8 V(+p); 1 Ω p–a; 4 Ω a–b (Io, Vo); 3 Ω b–0; fuente Vo/3 de b a tierra."""
    return [('V', 'p', '0', 8.0), ('R', 'p', 'a', 1.0), ('R', 'a', 'b', 4.0), ('R', 'b', '0', 3.0),
            ('F', 'b', '0', {'a': 1.0 / 3.0, 'b': -1.0 / 3.0})]  # fmt: skip


def problema_4_28():
    """Corriente Io por el 4 Ω de la figura 4.96, con una fuente de corriente controlada por la tensión de ese 4 Ω."""
    # Vo/3 ∥ 3 Ω → fuente de tensión 3·Vo/3 = Vo en serie con 3 Ω, con vb = 3Io − Vo. Con Vo = 4Io, LTK en el
    # lazo: 8 = (1 + 4 + 3)·Io − 4Io.
    io = 8.0 / (1.0 + 4.0 + 3.0 - 4.0)
    return {
        'Io [A]': io,
        'metodo': 'La fuente dependiente con el 3 Ω pasa a una fuente de tensión Vo = 4Io en serie que se opone a la '
        'caída del 3 Ω; LTK en el lazo.',
    }


def circuito_4_29():
    """Figura 4.97: 3 mA que entra a T; 4 kΩ T–R; 2 kΩ T–m; fuente 3vo (+R, −m); 1 kΩ R–0 (vo)."""
    return [('I', '0', 't', 3e-3), ('R', 't', 'r', 4e3), ('R', 't', 'm', 2e3), ('E', 'r', 'm', {'r': 3.0}),
            ('R', 'r', '0', 1e3)]  # fmt: skip


def problema_4_29():
    """Tensión vo del 1 kΩ de la figura 4.97, con una fuente de tensión controlada por vo.

    Planteo: el 4 kΩ y la rama 2 kΩ + 3vo van los dos de T a R, así que la fuente de 3 mA queda en serie con el
    paralelo de esas ramas y con el 1 kΩ: toda su corriente pasa por el 1 kΩ, sea cual sea la fuente dependiente.
    """
    return {
        'vo [V]': 3e-3 * 1e3,
        'metodo': 'La fuente de 3 mA está en serie con el 1 kΩ (las otras ramas van de T a R): vo = 3 mA · 1 kΩ.',
    }


def circuito_4_30():
    """Figura 4.98: 12 V(+a); 24 Ω a–b (ix); 30 Ω b–0; 60 Ω b–c; 10 Ω c–0; fuente 0.7ix que entra a c."""
    return [('V', 'a', '0', 12.0), ('V', 'a', 'a2', 0.0, 'ix'), ('R', 'a2', 'b', 24.0), ('R', 'b', '0', 30.0),
            ('R', 'b', 'c', 60.0), ('R', 'c', '0', 10.0), ('F', '0', 'c', {'i(ix)': 0.7})]  # fmt: skip


def problema_4_30():
    """Corriente ix de la fuente de 12 V de la figura 4.98."""
    # 0.7ix ∥ 10 Ω → 7ix en serie con 10 Ω; con 60 Ω: 7ix en serie con 70 Ω.
    # LCK en b: ix = vb/30 + (vb − 7ix)/70, y en la rama de la fuente: ix = (12 − vb)/24. Incógnitas (vb, ix).
    a = np.array([[-(1.0 / 30.0 + 1.0 / 70.0), 1.0 + 7.0 / 70.0], [1.0 / 24.0, 1.0]])
    vb, ix = np.linalg.solve(a, np.array([0.0, 12.0 / 24.0]))
    return {
        'ix [A]': float(ix),
        'metodo': '0.7ix ∥ 10 Ω → fuente 7ix en serie con 10 Ω, y con el 60 Ω, 70 Ω; LCK en b con ix = (12 − vb)/24.',
    }


def circuito_4_31():
    """Figura 4.99: 12 V(+a); 3 Ω a–b (vx); 8 Ω b–0; 6 Ω b–c; fuente 2vx (+c)."""
    return [('V', 'a', '0', 12.0), ('R', 'a', 'b', 3.0), ('R', 'b', '0', 8.0), ('R', 'b', 'c', 6.0),
            ('E', 'c', '0', {'a': 2.0, 'b': -2.0})]  # fmt: skip


def problema_4_31():
    """Tensión vx del 3 Ω de la figura 4.99, con una fuente de tensión controlada por vx."""
    # 12 V con 3 Ω → 4 A ∥ 3 Ω; 2vx con 6 Ω → vx/3 A ∥ 6 Ω. En b: 4 + vx/3 = vb(1/3 + 1/8 + 1/6), vb = 12 − vx.
    g = 1.0 / 3.0 + 1.0 / 8.0 + 1.0 / 6.0
    vx = (12.0 * g - 4.0) / (g + 1.0 / 3.0)
    return {
        'vx [V]': vx,
        'metodo': 'Las dos fuentes de tensión con su resistor en serie pasan a fuentes de corriente; LCK en el nodo '
        'central con vb = 12 − vx.',
    }


def circuito_4_32():
    """Figura 4.100: 60 V(+a); 15 Ω a–b (ix); 50 Ω b–0; 10 Ω b–c; fuente 0.5ix b→c; 40 Ω c–0."""
    return [('V', 'a', '0', 60.0), ('V', 'a', 'a2', 0.0, 'ix'), ('R', 'a2', 'b', 15.0), ('R', 'b', '0', 50.0),
            ('R', 'b', 'c', 10.0), ('F', 'b', 'c', {'i(ix)': 0.5}), ('R', 'c', '0', 40.0)]  # fmt: skip


def problema_4_32():
    """Corriente ix de la fuente de 60 V de la figura 4.100."""
    # 0.5ix ∥ 10 Ω → 5ix en serie con 10 Ω (+ hacia c); con el 40 Ω, una rama b–0 de 50 Ω y fuente 5ix.
    # LCK en b: ix = vb/50 + (vb + 5ix)/50, con ix = (60 − vb)/15.
    a = np.array([[2.0 / 50.0, 5.0 / 50.0 - 1.0], [1.0 / 15.0, 1.0]])
    vb, ix = np.linalg.solve(a, np.array([0.0, 4.0]))
    return {
        'ix [A]': float(ix),
        'metodo': '0.5ix ∥ 10 Ω → fuente 5ix en serie con 10 Ω y el 40 Ω; LCK en b con ix = (60 − vb)/15.',
    }


# --- Secciones 4.5 y 4.6: teoremas de Thevenin y Norton ---

METODO_THEVENIN = 'VTh: tensión de circuito abierto (análisis nodal); RTh: fuentes apagadas, reducción serie-paralelo.'
METODO_DEPENDIENTE = 'VTh de circuito abierto; RTh con una fuente de prueba de 1 A (hay fuentes dependientes).'


def circuito_4_33a():
    """Figura 4.101a: 20 V(+p); 10 Ω p–1; 40 Ω 1–2; el terminal 2 es la referencia."""
    return [('V', 'p', '0', 20.0), ('R', 'p', '1', 10.0), ('R', '1', '0', 40.0)]


def circuito_4_33b():
    """Figura 4.101b: 2 A que entra a T (terminal 1); 30 Ω T–0; 60 Ω T–s; 30 V(+s); el terminal 2 es la referencia."""
    return [('I', '0', '1', 2.0), ('R', '1', '0', 30.0), ('R', '1', 's', 60.0), ('V', 's', '0', 30.0)]


def problema_4_33():
    """Equivalentes de Thevenin en los terminales 1-2 de los dos circuitos de la figura 4.101."""
    va, ra = _thevenin(circuito_4_33a(), '1')
    vb, rb = _thevenin(circuito_4_33b(), '1')
    return {
        'a) RTh [Ω]': ra,
        'a) VTh [V]': va,
        'b) RTh [Ω]': rb,
        'b) VTh [V]': vb,
        'metodo': 'a) divisor de tensión y 10∥40; b) LCK en el terminal 1 y 30∥60.',
    }


def circuito_4_34():
    """Figura 4.102: 40 V(+p); 10 Ω p–m; 40 Ω m–0; 20 Ω m–a; 3 A m→a; b es la referencia."""
    return [('V', 'p', '0', 40.0), ('R', 'p', 'm', 10.0), ('R', 'm', '0', 40.0), ('R', 'm', 'a', 20.0),
            ('I', 'm', 'a', 3.0)]  # fmt: skip


def problema_4_34():
    """Equivalente de Thevenin en a-b de la figura 4.102."""
    return {**_equivalentes(*_thevenin(circuito_4_34(), 'a'), norton=False), 'metodo': METODO_THEVENIN}


def problema_4_35():
    """Tensión vo del 5 Ω de la figura 4.80 (problema 4.12) con el equivalente de Thevenin que ve ese resistor."""
    sin_carga = [e for e in circuito_4_12() if e[:4] != ('R', 'b', 'c', 5.0)]
    vth, rth = _thevenin(sin_carga, 'b', 'c')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'vo [V]': vth * 5.0 / (rth + 5.0),
        'metodo': 'Thevenin entre los extremos del 5 Ω (RTh = 6∥3 + 12∥4) y divisor de tensión con el 5 Ω.',
    }


def problema_4_36():
    """Figura 4.103: tres ramas en paralelo entre T y tierra: 10 Ω + 50 V, 12 Ω + 30 V (i hacia abajo) y 40 Ω.

    Planteo: se retira el 12 Ω y se calcula el equivalente de Thevenin entre sus extremos (el nodo T y el borne + de la
    fuente de 30 V, que queda fijo en 30 V).
    """
    sin_carga = [('V', 'p', '0', 50.0), ('R', 't', 'p', 10.0), ('R', 't', '0', 40.0), ('V', 'q', '0', 30.0)]
    vth, rth = _thevenin(sin_carga, 't', 'q')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'i [A]': vth / (rth + 12.0),
        'metodo': 'Thevenin visto por el 12 Ω: VTh = 40 − 30 V, RTh = 10∥40; i = VTh/(RTh + 12).',
    }


def circuito_4_37():
    """Figura 4.104: 120 V(+p); 20 Ω p–m; 40 Ω m–n; 2 A n→m; 12 Ω n–0; a = n, b = 0."""
    return [('V', 'p', '0', 120.0), ('R', 'p', 'm', 20.0), ('R', 'm', 'a', 40.0), ('I', 'a', 'm', 2.0),
            ('R', 'a', '0', 12.0)]  # fmt: skip


def problema_4_37():
    """Equivalente de Norton en a-b de la figura 4.104."""
    return {
        **_equivalentes(*_thevenin(circuito_4_37(), 'a'), thevenin=False),
        'metodo': 'IN: corriente de cortocircuito (el 12 Ω queda en corto); RN = 12∥(20 + 40).',
    }


def problema_4_38():
    """Figura 4.105: 3 A que entra a L; 16 Ω L–0; 4 Ω L–M; 5 Ω + 12 V(+) de M a tierra; 1 Ω M–R; 10 Ω R–0 (Vo).

    El enunciado pide «RL», pero la figura no tiene ningún RL: se toma el 10 Ω como carga, se calcula su equivalente
    de Thevenin y con él Vo.
    """
    sin_carga = [('I', '0', 'l', 3.0), ('R', 'l', '0', 16.0), ('R', 'l', 'm', 4.0), ('R', 'm', 'q', 5.0),
                 ('V', 'q', '0', 12.0), ('R', 'm', 'r', 1.0)]  # fmt: skip
    vth, rth = _thevenin(sin_carga, 'r')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'Vo [V]': vth * 10.0 / (rth + 10.0),
        'metodo': 'Thevenin visto por el 10 Ω: RTh = 1 + 5∥20; Vo por divisor de tensión.',
        'nota': 'El enunciado nombra un RL que la figura no tiene; se toma como carga el 10 Ω, sobre el que está Vo.',
    }


def circuito_4_39():
    """Figura 4.106: 3 A a→L; 10 Ω L–M; 10 Ω + 24 V(+) de L a tierra; 5 Ω M–0; 16 Ω M–a; b = 0."""
    return [('I', 'a', 'l', 3.0), ('R', 'l', 'm', 10.0), ('R', 'l', 'p', 10.0), ('V', 'p', '0', 24.0),
            ('R', 'm', '0', 5.0), ('R', 'm', 'a', 16.0)]  # fmt: skip


def problema_4_39():
    """Equivalente de Thevenin en a-b de la figura 4.106."""
    return {
        **_equivalentes(*_thevenin(circuito_4_39(), 'a'), norton=False),
        'metodo': 'VTh por análisis nodal en L y M; RTh = 16 + 5∥20 (la fuente de 3 A se abre).',
    }


def circuito_4_40():
    """Figura 4.107: 70 V(+L); 10 kΩ L–a (Vo); 20 kΩ a–R; fuente 4Vo (+R); b = 0."""
    return [('V', 'l', '0', 70.0), ('R', 'l', 'a', 10e3), ('R', 'a', 'r', 20e3),
            ('E', 'r', '0', {'l': 4.0, 'a': -4.0})]  # fmt: skip


def problema_4_40():
    """Equivalente de Thevenin en a-b de la figura 4.107, con una fuente de tensión controlada por Vo."""
    return {**_equivalentes(*_thevenin(circuito_4_40(), 'a'), 1e-3, 'kΩ', norton=False), 'metodo': METODO_DEPENDIENTE}


def circuito_4_41():
    """Figura 4.108: 1 A que entra a L; 6 Ω L–0; 14 V(+x, −L); 14 Ω x–a; 3 A a→0; 5 Ω a–0; b = 0."""
    return [('I', '0', 'l', 1.0), ('R', 'l', '0', 6.0), ('V', 'x', 'l', 14.0), ('R', 'x', 'a', 14.0),
            ('I', 'a', '0', 3.0), ('R', 'a', '0', 5.0)]  # fmt: skip


def problema_4_41():
    """Equivalentes de Thevenin y Norton en a-b de la figura 4.108."""
    return {**_equivalentes(*_thevenin(circuito_4_41(), 'a')), 'metodo': METODO_THEVENIN}


def circuito_4_42():
    """Figura 4.109, con a y b como terminales.

    Elementos: 10 Ω a–p; 30 V(+p); 10 Ω a–M; 5 A que entra a M; 10 Ω M–0; 20 Ω M–b; 20 Ω M–q; 20 V(+b, −q);
    10 Ω b–0.
    """
    return [('R', 'a', 'p', 10.0), ('V', 'p', '0', 30.0), ('R', 'a', 'm', 10.0), ('I', '0', 'm', 5.0),
            ('R', 'm', '0', 10.0), ('R', 'm', 'b', 20.0), ('R', 'm', 'q', 20.0), ('V', 'b', 'q', 20.0),
            ('R', 'b', '0', 10.0)]  # fmt: skip


def problema_4_42():
    """Equivalente de Thevenin entre a y b de la figura 4.109 (ninguno de los dos terminales es la referencia)."""
    return {
        **_equivalentes(*_thevenin(circuito_4_42(), 'a', 'b'), norton=False),
        'metodo': 'VTh = va − vb por análisis nodal; RTh con las fuentes apagadas, por análisis nodal con 1 A.',
    }


def problema_4_43():
    """Figura 4.110: 20 V(+p); 10 Ω p–a; 10 Ω a–0; 6 Ω a–b (ix de b hacia a); 5 Ω b–0; 2 A que entra a b.

    Planteo: Thevenin entre a y b sin el 6 Ω; ix = (vb − va)/(RTh + 6).
    """
    sin_6 = [('V', 'p', '0', 20.0), ('R', 'p', 'a', 10.0), ('R', 'a', '0', 10.0), ('R', 'b', '0', 5.0),
             ('I', '0', 'b', 2.0)]  # fmt: skip
    vth, rth = _thevenin(sin_6, 'a', 'b')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'ix [A]': -vth / (rth + 6.0),
        'metodo': 'Sin el 6 Ω: va = 10 V (divisor) y vb = 10 V (2 A · 5 Ω), RTh = 10∥10 + 5; ix = −VTh/(RTh + 6).',
    }


def circuito_4_44():
    """Figura 4.111 (c es la referencia): 24 V(+p, −n); 3 Ω p–m; 1 Ω m–a; 4 Ω m–b; 5 Ω b–c; 2 A c→b; 2 Ω n–c."""
    return [('V', 'p', 'n', 24.0), ('R', 'p', 'm', 3.0), ('R', 'm', 'a', 1.0), ('R', 'm', 'b', 4.0),
            ('R', 'b', '0', 5.0), ('I', '0', 'b', 2.0), ('R', 'n', '0', 2.0)]  # fmt: skip


def problema_4_44():
    """Equivalentes de Thevenin de la figura 4.111 vistos desde a-b y desde b-c."""
    vab, rab = _thevenin(circuito_4_44(), 'a', 'b')
    vbc, rbc = _thevenin(circuito_4_44(), 'b')
    return {
        'a) VTh [V]': vab,
        'a) RTh [Ω]': rab,
        'b) VTh [V]': vbc,
        'b) RTh [Ω]': rbc,
        'metodo': 'Análisis nodal a circuito abierto; RTh con las fuentes apagadas: 1 + 4∥(5 + 3 + 2) y 5∥(4 + 5).',
    }


def circuito_4_45():
    """Figura 4.112: 4 A que entra a T; 6 Ω T–0; 6 Ω T–a; 4 Ω a–0; b = 0."""
    return [('I', '0', 't', 4.0), ('R', 't', '0', 6.0), ('R', 't', 'a', 6.0), ('R', 'a', '0', 4.0)]


def problema_4_45():
    """Equivalente de Norton en a-b de la figura 4.112."""
    return {
        **_equivalentes(*_thevenin(circuito_4_45(), 'a'), thevenin=False),
        'metodo': 'IN: divisor de corriente entre los dos 6 Ω con a-b en corto; RN = 4∥(6 + 6).',
    }


def circuito_4_46():
    """Figura 4.113: 4 A que entra a T; 10 Ω T–0; 10 Ω T–a; 20 Ω a–0; b = 0."""
    return [('I', '0', 't', 4.0), ('R', 't', '0', 10.0), ('R', 't', 'a', 10.0), ('R', 'a', '0', 20.0)]


def problema_4_46():
    """Equivalente de Norton en a-b de la figura 4.113."""
    return {
        **_equivalentes(*_thevenin(circuito_4_46(), 'a'), thevenin=False),
        'metodo': 'IN: divisor de corriente entre los dos 10 Ω con a-b en corto; RN = 20∥(10 + 10).',
        'nota': 'El pie de la figura 4.101 también menciona este problema; se usa la figura 4.113, que cita el '
        'enunciado.',
    }


def circuito_4_47():
    """Figura 4.114: 30 V(+p); 12 Ω p–a; 60 Ω a–0 (Vx); fuente 2Vx de a a tierra; b = 0."""
    return [('V', 'p', '0', 30.0), ('R', 'p', 'a', 12.0), ('R', 'a', '0', 60.0), ('F', 'a', '0', {'a': 2.0})]


def problema_4_47():
    """Equivalentes de Thevenin y Norton en a-b de la figura 4.114, con una fuente de corriente controlada por Vx."""
    return {
        **_equivalentes(*_thevenin(circuito_4_47(), 'a')),
        'metodo': 'LCK en a; la fuente 2Vx en paralelo equivale a una conductancia de 2 S, así que RTh = 12∥60∥0.5 Ω.',
    }


def circuito_4_48():
    """Figura 4.115: 2 A que entra a T; 4 Ω T–0 (io); fuente 10io (+T, −x); 2 Ω x–a; b = 0."""
    return [('I', '0', 't', 2.0), ('V', 't', 't2', 0.0, 'io'), ('R', 't2', '0', 4.0),
            ('E', 't', 'x', {'i(io)': 10.0}), ('R', 'x', 'a', 2.0)]  # fmt: skip


def problema_4_48():
    """Equivalente de Norton en a-b de la figura 4.115, con una fuente de tensión controlada por io."""
    return {**_equivalentes(*_thevenin(circuito_4_48(), 'a'), thevenin=False), 'metodo': METODO_DEPENDIENTE}


def problema_4_49():
    """Equivalente de Norton en a-b del circuito de la figura 4.102 (el del problema 4.34)."""
    return {
        **_equivalentes(*_thevenin(circuito_4_34(), 'a'), thevenin=False),
        'metodo': 'IN = VTh/RTh con el equivalente de Thevenin del problema 4.34 (transformación de fuente).',
    }


def circuito_4_50_izquierda():
    """Figura 4.116 a la izquierda de a-b: 2 A que entra a L; 4 Ω L–0; 6 Ω L–x; 12 V(+x, −a); b = 0."""
    return [('I', '0', 'l', 2.0), ('R', 'l', '0', 4.0), ('R', 'l', 'x', 6.0), ('V', 'x', 'a', 12.0)]


def problema_4_50():
    """Norton de la parte izquierda de la figura 4.116 y corriente i del 5 Ω, en paralelo con 4 A en a-b."""
    vth, rth = _thevenin(circuito_4_50_izquierda(), 'a')
    i_n = vth / rth
    va = (i_n + 4.0) / (1.0 / rth + 1.0 / 5.0)
    return {
        'IN [A]': i_n,
        'RN [Ω]': rth,
        'i [A]': va / 5.0,
        'metodo': 'Norton de la izquierda (RN = 4 + 6); con la fuente de 4 A y el 5 Ω, LCK en a.',
    }


def circuito_4_51():
    """Figura 4.117: 120 V(+p); 6 Ω p–a; 3 Ω a–0; 4 Ω a–b; 6 A que entra a b; b unido a c; 2 Ω c–0; d = 0."""
    return [('V', 'p', '0', 120.0), ('R', 'p', 'a', 6.0), ('R', 'a', '0', 3.0), ('R', 'a', 'b', 4.0),
            ('I', '0', 'b', 6.0), ('R', 'b', '0', 2.0)]  # fmt: skip


def problema_4_51():
    """Equivalentes de Norton de la figura 4.117 vistos desde a-b y desde c-d (c es el mismo nodo que b)."""
    vab, rab = _thevenin(circuito_4_51(), 'a', 'b')
    vcd, rcd = _thevenin(circuito_4_51(), 'b')
    return {
        'a) IN [A]': vab / rab,
        'a) RN [Ω]': rab,
        'b) IN [A]': vcd / rcd,
        'b) RN [Ω]': rcd,
        'metodo': 'Corrientes de cortocircuito por análisis nodal; RN = 4∥(6∥3 + 2) y 2∥(4 + 6∥3).',
    }


def circuito_4_52():
    """Figura 4.118: 6 V(+p); 3 kΩ p–q; q unido a tierra por un conductor (Io); fuente 20Io a→0; 2 kΩ a–0."""
    return [('V', 'p', '0', 6.0), ('R', 'p', 'q', 3e3), ('V', 'q', '0', 0.0, 'io'), ('F', 'a', '0', {'i(io)': 20.0}),
            ('R', 'a', '0', 2e3)]  # fmt: skip


def problema_4_52():
    """Equivalente de Thevenin en a-b del modelo de transistor de la figura 4.118."""
    return {
        **_equivalentes(*_thevenin(circuito_4_52(), 'a'), 1e-3, 'kΩ', norton=False),
        'metodo': 'Io = 6 V/3 kΩ; la fuente 20Io circula por el 2 kΩ: VTh = −20Io·2 kΩ; RTh = 2 kΩ.',
    }


def circuito_4_53():
    """Figura 4.119: 18 V(+p); 6 Ω p–m; 3 Ω m–0 (vo); 2 Ω m–a; fuente 0.25vo a→m; b = 0."""
    return [('V', 'p', '0', 18.0), ('R', 'p', 'm', 6.0), ('R', 'm', '0', 3.0), ('R', 'm', 'a', 2.0),
            ('F', 'a', 'm', {'m': 0.25})]  # fmt: skip


def problema_4_53():
    """Equivalente de Norton en a-b de la figura 4.119, con una fuente de corriente controlada por vo."""
    return {**_equivalentes(*_thevenin(circuito_4_53(), 'a'), thevenin=False), 'metodo': METODO_DEPENDIENTE}


def circuito_4_54():
    """Figura 4.120: 3 V(+p); 1 kΩ p–q (Io); fuente 2Vx (+q); fuente 40Io a→0; 50 Ω a–0 (Vx); b = 0."""
    return [('V', 'p', '0', 3.0), ('V', 'p', 'p2', 0.0, 'io'), ('R', 'p2', 'q', 1e3), ('E', 'q', '0', {'a': 2.0}),
            ('F', 'a', '0', {'i(io)': 40.0}), ('R', 'a', '0', 50.0)]  # fmt: skip


def problema_4_54():
    """Equivalente de Thevenin en a-b de la figura 4.120 (dos fuentes dependientes cruzadas)."""
    return {**_equivalentes(*_thevenin(circuito_4_54(), 'a'), norton=False), 'metodo': METODO_DEPENDIENTE}


def circuito_4_55():
    """Figura 4.121: 2 V(+p); 8 kΩ p–q (I); fuente 0.001Vab (+q); fuente 80I a→0; 50 kΩ a–0 (Vab); b = 0."""
    return [('V', 'p', '0', 2.0), ('V', 'p', 'p2', 0.0, 'i'), ('R', 'p2', 'q', 8e3), ('E', 'q', '0', {'a': 1e-3}),
            ('F', 'a', '0', {'i(i)': 80.0}), ('R', 'a', '0', 50e3)]  # fmt: skip


def problema_4_55():
    """Equivalente de Norton en a-b de la figura 4.121 (dos fuentes dependientes cruzadas)."""
    return {
        **_equivalentes(*_thevenin(circuito_4_55(), 'a'), 1e-3, 'kΩ', 'mA', 1e3, thevenin=False),
        'metodo': METODO_DEPENDIENTE,
    }


def problema_4_56():
    """Figura 4.122: 36 V(+p); 12 kΩ p–m; 24 kΩ m–0; 2 kΩ m–n; 3 mA n→0; 10 kΩ n–r; 1 kΩ r–0 (Vo).

    Planteo: equivalente de Norton visto por el 1 kΩ; Vo = IN·(RN∥1 kΩ).
    """
    sin_carga = [('V', 'p', '0', 36.0), ('R', 'p', 'm', 12e3), ('R', 'm', '0', 24e3), ('R', 'm', 'n', 2e3),
                 ('I', 'n', '0', 3e-3), ('R', 'n', 'r', 10e3)]  # fmt: skip
    vth, rth = _thevenin(sin_carga, 'r')
    return {
        'IN [mA]': vth / rth * 1e3,
        'RN [kΩ]': rth * 1e-3,
        'Vo [V]': vth / rth * _par(rth, 1e3),
        'metodo': 'Norton visto por el 1 kΩ: RN = 10 + 2 + 12∥24 kΩ; Vo = IN·(RN∥1 kΩ).',
        'nota': 'El pie de la figura 4.83 también menciona este problema; se usa la figura 4.122, que cita el '
        'enunciado.',
    }


def circuito_4_57():
    """Figura 4.123: 50 V(+p); 3 Ω p–m; 6 Ω m–0 (vx); 2 Ω m–a; fuente 0.5vx que entra a a; 10 Ω a–0; b = 0."""
    return [('V', 'p', '0', 50.0), ('R', 'p', 'm', 3.0), ('R', 'm', '0', 6.0), ('R', 'm', 'a', 2.0),
            ('F', '0', 'a', {'m': 0.5}), ('R', 'a', '0', 10.0)]  # fmt: skip


def problema_4_57():
    """Equivalentes de Thevenin y Norton en a-b de la figura 4.123, con una fuente controlada por vx."""
    return {**_equivalentes(*_thevenin(circuito_4_57(), 'a')), 'metodo': METODO_DEPENDIENTE}


def corriente_4_58(v_prueba, vs, r1, r2, beta):
    """Corriente que entra por el terminal de carga de la figura 4.124 al fijar en él la tensión v_prueba."""
    elementos = [('V', 'p', '0', vs), ('V', 'p', 'p2', 0.0, 'ib'), ('R', 'p2', 'm', r1), ('R', 'm', '0', r2),
                 ('F', 'o', 'm', {'i(ib)': beta}), ('V', 'o', '0', v_prueba, 'prueba')]  # fmt: skip
    return -_nodal(elementos)['i(prueba)']


def problema_4_58():
    """Figura 4.124: vs(+p); R1 p–m (ib); R2 m–0; fuente βib que va del nodo de carga o al nodo m; RL o–0.

    Planteo: el terminal de la carga sólo se conecta a la red por la fuente de corriente βib. Con vs apagada y una
    tensión de prueba en el terminal, la LCK en m da (1 + β)ib = vm/R2 con ib = −vm/R1, que sólo se cumple con
    vm = 0 e ib = 0: la corriente de prueba es nula para cualquier tensión, así que R_Th es infinita.
    """
    return {
        'RTh': '$\\infty$',
        'metodo': 'Fuente de prueba en el terminal de carga con vs apagada: la corriente es nula, RTh infinita.',
        'nota': 'La carga ve una fuente de corriente ideal (sólo tiene equivalente de Norton, de conductancia nula).',
    }


def circuito_4_59():
    """Figura 4.125: 8 A que entra a T; 10 Ω T–a; 50 Ω a–0; 20 Ω T–b; 40 Ω b–0."""
    return [('I', '0', 't', 8.0), ('R', 't', 'a', 10.0), ('R', 'a', '0', 50.0), ('R', 't', 'b', 20.0),
            ('R', 'b', '0', 40.0)]  # fmt: skip


def problema_4_59():
    """Equivalentes de Thevenin y Norton entre a y b de la figura 4.125."""
    return {
        **_equivalentes(*_thevenin(circuito_4_59(), 'a', 'b')),
        'metodo': 'Las dos ramas de 60 Ω se reparten los 8 A; VTh = va − vb; con la fuente abierta, '
        'RTh = (10 + 20)∥(50 + 40).',
    }


def circuito_4_60():
    """Figura 4.126, con b como referencia.

    Elementos: 2 A a→b; 18 V(+a, −n1); 4 Ω n1–n2; 3 A n2→n1; 6 Ω n2–b; 10 V(+a, −n3); 5 Ω n3–b.
    """
    return [('I', 'a', '0', 2.0), ('V', 'a', 'n1', 18.0), ('R', 'n1', 'n2', 4.0), ('I', 'n2', 'n1', 3.0),
            ('R', 'n2', '0', 6.0), ('V', 'a', 'n3', 10.0), ('R', 'n3', '0', 5.0)]  # fmt: skip


def problema_4_60():
    """Equivalentes de Thevenin y Norton en a-b de la figura 4.126 (circuito dibujado en un círculo)."""
    return {
        **_equivalentes(*_thevenin(circuito_4_60(), 'a')),
        'metodo': 'VTh por análisis nodal (supernodo con las dos fuentes de tensión); RTh = (4 + 6)∥5.',
    }


def circuito_4_61():
    """Figura 4.127, con b como referencia.

    Elementos: 12 V(+T, −p); 2 Ω p–0; 2 Ω T–a; 6 Ω T–M; 6 Ω a–M; 6 Ω M–q; 12 V(+0, −q); 12 V(+a, −r); 2 Ω r–0.
    """
    return [('V', 't', 'p', 12.0), ('R', 'p', '0', 2.0), ('R', 't', 'a', 2.0), ('R', 't', 'm', 6.0),
            ('R', 'a', 'm', 6.0), ('R', 'm', 'q', 6.0), ('V', '0', 'q', 12.0), ('V', 'a', 'r', 12.0),
            ('R', 'r', '0', 2.0)]  # fmt: skip


def problema_4_61():
    """Equivalentes de Thevenin y Norton en a-b de la figura 4.127 (tres fuentes de 12 V)."""
    return {
        **_equivalentes(*_thevenin(circuito_4_61(), 'a')),
        'metodo': 'Análisis nodal en T, a y M; RTh con las fuentes en corto, por análisis nodal con 1 A.',
    }


def circuito_4_62():
    """Figura 4.128, con b como referencia.

    Elementos: fuente 0.1io M→a; 10 Ω a–M (vo); 20 Ω M–0 (io); 40 Ω M–q; fuente 2vo (+q).
    """
    return [('F', 'm', 'a', {'i(io)': 0.1}), ('R', 'a', 'm', 10.0), ('V', 'm', 'm2', 0.0, 'io'),
            ('R', 'm2', '0', 20.0), ('R', 'm', 'q', 40.0), ('E', 'q', '0', {'a': 2.0, 'm': -2.0})]  # fmt: skip


def problema_4_62():
    """Equivalente de Thevenin en a-b de la figura 4.128, que sólo tiene fuentes dependientes."""
    return {
        **_equivalentes(*_thevenin(circuito_4_62(), 'a'), norton=False),
        'metodo': 'Sin fuentes independientes VTh = 0; RTh con una fuente de prueba de 1 A en a.',
    }


def circuito_4_63():
    """Figura 4.129: 20 Ω T–0 (vo); 10 Ω T–a; fuente 0.5vo que entra a a; b = 0."""
    return [('R', 't', '0', 20.0), ('R', 't', 'a', 10.0), ('F', '0', 'a', {'t': 0.5})]


def problema_4_63():
    """Equivalente de Norton de la figura 4.129, que sólo tiene una fuente dependiente."""
    return {
        **_equivalentes(*_thevenin(circuito_4_63(), 'a'), thevenin=False),
        'metodo': 'Sin fuentes independientes IN = 0; RN con una fuente de prueba: vo = 2/3 de la tensión aplicada.',
        'nota': 'RN es negativa: la fuente dependiente entrega más corriente de la que absorben los resistores.',
    }


def circuito_4_64():
    """Figura 4.130: fuente 10ix (+L); 4 Ω L–m; 2 Ω m–0 (ix); 1 Ω m–a; b = 0."""
    return [('E', 'l', '0', {'m': 5.0}), ('R', 'l', 'm', 4.0), ('R', 'm', '0', 2.0), ('R', 'm', 'a', 1.0)]


def problema_4_64():
    """Equivalente de Thevenin en a-b de la figura 4.130; la fuente 10ix vale 5vm porque ix = vm/2."""
    return {
        **_equivalentes(*_thevenin(circuito_4_64(), 'a'), norton=False),
        'metodo': 'Sin fuentes independientes VTh = 0; con 1 A en a, LCK en m da vm = −2 V y RTh = vm/1 A + 1 Ω.',
        'nota': 'RTh es negativa por la fuente dependiente.',
    }


def problema_4_65():
    """Figura 4.131: 32 V(+p); 4 Ω p–m; 12 Ω m–0; 2 Ω m–a; una carga entre a y tierra con corriente Io y tensión Vo.

    Planteo: Vo = VTh − RTh·Io, con el equivalente de Thevenin que ve la carga.
    """
    vth, rth = _thevenin([('V', 'p', '0', 32.0), ('R', 'p', 'm', 4.0), ('R', 'm', '0', 12.0), ('R', 'm', 'a', 2.0)],
                         'a')  # fmt: skip
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'relación': f'$V_o = {vth:g} - {rth:g}I_o$ (Vo en V, Io en A)',
        'metodo': 'Equivalente de Thevenin visto por la carga: divisor 32·12/16 y RTh = 2 + 4∥12.',
    }


# --- Sección 4.8: máxima transferencia de potencia ---


def _maxima_potencia(vth, rth, escala_r=1.0, unidad_r='Ω', nombre='R'):
    """Resistencia de carga igual a RTh y potencia máxima VTh²/(4RTh)."""
    return {f'{nombre} [{unidad_r}]': rth * escala_r, 'p máx [W]': vth**2 / (4.0 * rth)}


def circuito_4_66():
    """Figura 4.132 sin la carga R (que va de m a n): 20 V(+p); 3 Ω p–m; 2 Ω m–x; 10 V(+n, −x); 5 Ω n–0; 6 A n→0."""
    return [('V', 'p', '0', 20.0), ('R', 'p', 'm', 3.0), ('R', 'm', 'x', 2.0), ('V', 'n', 'x', 10.0),
            ('R', 'n', '0', 5.0), ('I', 'n', '0', 6.0)]  # fmt: skip


def problema_4_66():
    """Máxima potencia en el resistor variable R de la figura 4.132, conectado en paralelo con la rama 2 Ω + 10 V."""
    vth, rth = _thevenin(circuito_4_66(), 'm', 'n')
    return {
        'VTh [V]': vth,
        **_maxima_potencia(vth, rth),
        'metodo': 'Thevenin entre los extremos de R: RTh = 2∥(3 + 5); R = RTh y p = VTh²/(4RTh).',
    }


def circuito_4_67():
    """Figura 4.133 sin R: puente con 80 Ω L–T, 20 Ω T–N, 10 Ω L–B, 90 Ω B–N y 40 V(+L, −N); R va de T a B."""
    return [('V', 'l', '0', 40.0), ('R', 'l', 't', 80.0), ('R', 't', '0', 20.0), ('R', 'l', 'b', 10.0),
            ('R', 'b', '0', 90.0)]  # fmt: skip


def problema_4_67():
    """Resistor variable R entre los vértices libres de un puente alimentado por 40 V (figura 4.133)."""
    vth, rth = _thevenin(circuito_4_67(), 't', 'b')
    return {
        **{f'{"ab"[k]}) {c}': v for k, (c, v) in enumerate(_maxima_potencia(vth, rth).items())},
        'metodo': 'Thevenin entre T y B: dos divisores de tensión (VTh = 8 − 36 V) y RTh = 80∥20 + 10∥90.',
    }


def potencia_10_ohm_4_68(r):
    """Potencia en el 10 Ω de la figura 4.134 en función del resistor serie R de la fuente de 12 V."""
    serie = ('R', 'p', 'm', r) if r > 0 else ('V', 'p', 'm', 0.0)  # R = 0 es un conductor
    elementos = [('V', 'p', '0', 12.0), serie, ('R', 'm', 'q', 10.0), ('V', 'q', '0', 8.0),
                 ('R', 'm', '0', 20.0)]  # fmt: skip
    v = _nodal(elementos)
    return (v['m'] - v['q']) ** 2 / 10.0


def problema_4_68():
    """Figura 4.134: 12 V(+p) con un R variable en serie hasta m; 10 Ω + 8 V(+) de m a tierra; 20 Ω m–0.

    Planteo: R está del lado de la fuente, no de la carga, así que no vale R = RTh. Con el equivalente de la izquierda
    (12·20/(R + 20) V y 20R/(R + 20) Ω), la corriente del 10 Ω es i = (80 − 8R)/(30R + 200), cuyo módulo es máximo
    en R = 0 (0.4 A; para R → ∞ tiende a 8/30 A).
    """
    return {
        'R [Ω]': 0.0,
        'p máx 10 Ω [W]': potencia_10_ohm_4_68(0.0),
        'metodo': 'i del 10 Ω en función de R: i = (80 − 8R)/(30R + 200); su módulo es máximo en R = 0.',
        'nota': 'R es la resistencia interna de la fuente, no la carga: la potencia en la carga es máxima con la '
        'menor resistencia de fuente posible.',
    }


def circuito_4_69():
    """Figura 4.135 sin R: 100 V(+p); 10 kΩ p–m; 40 kΩ m–0 (vo); 22 kΩ m–n; fuente 0.003vo que entra a n; 30 kΩ n–0."""
    return [('V', 'p', '0', 100.0), ('R', 'p', 'm', 10e3), ('R', 'm', '0', 40e3), ('R', 'm', 'n', 22e3),
            ('F', '0', 'n', {'m': 0.003}), ('R', 'n', '0', 30e3)]  # fmt: skip


def problema_4_69():
    """Máxima potencia en el resistor R conectado entre n y tierra en la figura 4.135."""
    vth, rth = _thevenin(circuito_4_69(), 'n')
    return {
        'VTh [V]': vth,
        'RTh [kΩ]': rth * 1e-3,
        'R = ∣RTh∣ [kΩ]': abs(rth) * 1e-3,
        'p formal VTh²/(4∣RTh∣) [W]': vth**2 / (4.0 * abs(rth)),
        'metodo': 'VTh por análisis nodal en m y n; RTh con una fuente de prueba de 1 A (la fuente dependiente '
        'realimenta a través del 22 kΩ).',
        'nota': 'Con los datos impresos RTh resulta negativa: la potencia VTh²R/(R + RTh)² crece sin límite cerca de '
        'R = ∣RTh∣, así que no hay un máximo finito; se da el valor formal de la fórmula con ∣RTh∣.',
    }


def circuito_4_70():
    """Figura 4.136 sin R (que va de r a s): 4 V(+p); 5 Ω p–m; 15 Ω m–0; 5 Ω m–r; fuente 3Vx m→r; 6 Ω 0–s (Vx)."""
    return [('V', 'p', '0', 4.0), ('R', 'p', 'm', 5.0), ('R', 'm', '0', 15.0), ('R', 'm', 'r', 5.0),
            ('F', 'm', 'r', {'s': -3.0}), ('R', '0', 's', 6.0)]  # fmt: skip


def problema_4_70():
    """Máxima potencia en el resistor variable R de la figura 4.136, con una fuente de corriente controlada por Vx."""
    vth, rth = _thevenin(circuito_4_70(), 'r', 's')
    return {
        'VTh [V]': vth,
        **_maxima_potencia(vth, rth),
        'metodo': 'A circuito abierto Vx = 0 y la fuente dependiente se anula; RTh con una fuente de prueba de 1 A.',
    }


def circuito_4_71():
    """Figura 4.137: 8 V(+p); 3 kΩ p–m; 1 kΩ m–0 (vo); fuente 120vo (+0, −q); 10 kΩ q–a; 40 kΩ a–0; b = 0."""
    return [('V', 'p', '0', 8.0), ('R', 'p', 'm', 3e3), ('R', 'm', '0', 1e3), ('E', 'q', '0', {'m': -120.0}),
            ('R', 'q', 'a', 10e3), ('R', 'a', '0', 40e3)]  # fmt: skip


def problema_4_71():
    """Resistor que, conectado en a-b, recibe la máxima potencia del circuito de la figura 4.137."""
    vth, rth = _thevenin(circuito_4_71(), 'a')
    return {
        'VTh [V]': vth,
        **_maxima_potencia(vth, rth, 1e-3, 'kΩ'),
        'metodo': 'vo = 2 V por divisor; la fuente −240 V con 10 kΩ y 40 kΩ: VTh por divisor, RTh = 10∥40 kΩ.',
    }


def circuito_4_72():
    """Figura 4.138 sin RL: 4 A que entra a L; 2 Ω L–0; 4 Ω L–m; 6 Ω m–a; 2 A m→a; 20 V(+0, −b)."""
    return [('I', '0', 'l', 4.0), ('R', 'l', '0', 2.0), ('R', 'l', 'm', 4.0), ('R', 'm', 'a', 6.0),
            ('I', 'm', 'a', 2.0), ('V', '0', 'b', 20.0)]  # fmt: skip


def problema_4_72():
    """Equivalente de Thevenin en a-b de la figura 4.138, corriente con RL = 8 Ω y máxima potencia."""
    vth, rth = _thevenin(circuito_4_72(), 'a', 'b')
    return {
        'a) VTh [V]': vth,
        'a) RTh [Ω]': rth,
        'b) i con 8 Ω [A]': vth / (rth + 8.0),
        'c) RL [Ω]': rth,
        'd) p máx [W]': vth**2 / (4.0 * rth),
        'metodo': 'VTh = 4 A·2 Ω + 2 A·6 Ω + 20 V (la corriente de 4 A no circula por el 4 Ω ni el 6 Ω a circuito '
        'abierto); RTh = 2 + 4 + 6.',
    }


def circuito_4_73():
    """Figura 4.139 sin R: puente con 10 Ω L–T, 25 Ω T–N, 20 Ω L–B, 5 Ω B–N y 60 V(+T, −B); R va de L a N."""
    return [('V', 't', '0', 60.0), ('R', 'l', 't', 10.0), ('R', 't', 'n', 25.0), ('R', 'l', '0', 20.0),
            ('R', '0', 'n', 5.0)]  # fmt: skip


def problema_4_73():
    """Máxima potencia en el resistor variable R que cruza el puente de la figura 4.139."""
    vth, rth = _thevenin(circuito_4_73(), 'l', 'n')
    return {
        'VTh [V]': vth,
        **_maxima_potencia(vth, rth),
        'metodo': 'Thevenin entre L y N: dos divisores (40 V y 10 V) y RTh = 10∥20 + 25∥5.',
    }


def thevenin_4_74(vs, r1, r2, r3, r4):
    """(VTh, RTh) entre L y N del puente de la figura 4.140 (VTh = vL − vN)."""
    return vs * (r2 / (r1 + r2) - r4 / (r3 + r4)), _par(r1, r2) + _par(r3, r4)


def problema_4_74():
    """Puente de la figura 4.140: vs entre los vértices T y B; R1 T–L, R2 L–B, R3 T–N, R4 N–B; carga RL de L a N."""
    return {
        'RL': '$\\dfrac{R_1R_2}{R_1+R_2}+\\dfrac{R_3R_4}{R_3+R_4}$',
        'VTh': '$v_s\\left(\\dfrac{R_2}{R_1+R_2}-\\dfrac{R_4}{R_3+R_4}\\right)$',
        'p máx': '$\\dfrac{V_{Th}^2}{4R_L}$',
        'metodo': 'Thevenin entre L y N: diferencia de dos divisores de tensión; con vs en corto, R1∥R2 en serie '
        'con R3∥R4.',
    }


def problema_4_75():
    """Figura 4.141: fuentes de 1 V, 2 V y 3 V, cada una con un resistor R en serie, unidas en un nodo con la carga.

    Planteo: VTh = (1 + 2 + 3)/3 = 2 V (Millman) y RTh = R/3; la potencia máxima VTh²/(4RTh) = 3/R debe ser 3 mW.
    """
    vth = (1.0 + 2.0 + 3.0) / 3.0
    r = 3.0 * vth**2 / (4.0 * 3e-3)
    return {
        'R [kΩ]': r * 1e-3,
        'metodo': 'Millman: VTh = 2 V y RTh = R/3; VTh²/(4R/3) = 3 mW.',
    }


# --- Sección 4.9: comprobación de teoremas de circuitos con PSpice ---

NOTA_PSPICE = 'El libro pide PSpice; se usa ngspice: la prueba simula la netlist {} a circuito abierto y en corto.'


def problema_4_76():
    """Problema 4.34 (figura 4.102) resuelto por simulación."""
    return {
        **_equivalentes(*_thevenin(circuito_4_34(), 'a'), norton=False),
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-76.cir'),
    }


def problema_4_77():
    """Problema 4.44 (figura 4.111, terminales a-b y b-c) resuelto por simulación."""
    resultado = problema_4_44()
    return {
        **{k: v for k, v in resultado.items() if k not in ('metodo', 'nota')},
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-77.cir'),
    }


def problema_4_78():
    """Problema 4.52 (figura 4.118) resuelto por simulación."""
    return {
        **_equivalentes(*_thevenin(circuito_4_52(), 'a'), 1e-3, 'kΩ', norton=False),
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-78.cir'),
    }


def problema_4_79():
    """Equivalente de Thevenin de la figura 4.123 (la del problema 4.57) por simulación."""
    return {
        **_equivalentes(*_thevenin(circuito_4_57(), 'a'), norton=False),
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-79.cir'),
    }


def problema_4_80():
    """Equivalente de Thevenin de la figura 4.125 (la del problema 4.59) por simulación."""
    return {
        **_equivalentes(*_thevenin(circuito_4_59(), 'a', 'b'), norton=False),
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-80.cir'),
    }


def problema_4_81():
    """Equivalente de Thevenin de la figura 4.126 (la del problema 4.60) por simulación."""
    return {
        **_equivalentes(*_thevenin(circuito_4_60(), 'a'), norton=False),
        'metodo': 'Análisis nodal en Python y simulación en ngspice (VTh = voc, RTh = voc/isc).',
        'nota': NOTA_PSPICE.format('problema-4-81.cir'),
    }


# --- Sección 4.10: aplicaciones ---


def problema_4_82():
    """Batería con corriente de cortocircuito de 20 A y tensión de circuito abierto de 12 V, cargada con 2 Ω."""
    rth = 12.0 / 20.0
    i = 12.0 / (rth + 2.0)
    return {
        'p [W]': 2.0 * i**2,
        'metodo': 'RTh = voc/isc = 0.6 Ω; i = 12/(0.6 + 2) y p = 2i².',
    }


def problema_4_83():
    """Mediciones en dos terminales: 12 V a circuito abierto y 1.5 A en cortocircuito."""
    return {'VTh [V]': 12.0, 'RTh [Ω]': 12.0 / 1.5, 'metodo': 'VTh = voc y RTh = voc/isc.'}


def problema_4_84():
    """Batería de 12 V en vacío que cae a 10.8 V con una carga de 4 Ω."""
    i = 10.8 / 4.0
    return {'VTh [V]': 12.0, 'RTh [Ω]': (12.0 - 10.8) / i, 'metodo': 'i = 10.8/4; la caída interna 1.2 V es RTh·i.'}


def problema_4_85():
    """Red lineal que da 6 V sobre 10 kΩ y 12 V sobre 30 kΩ; luego se conecta 20 kΩ.

    Planteo: v = VTh·R/(R + RTh) en las dos mediciones; restando, (6/10k − 12/30k)·RTh = 12 − 6.
    """
    a = np.array([[1.0, -6.0 / 10e3], [1.0, -12.0 / 30e3]])  # VTh − (v/R)·RTh = v
    vth, rth = np.linalg.solve(a, np.array([6.0, 12.0]))
    return {
        'a) VTh [V]': float(vth),
        'a) RTh [kΩ]': float(rth) * 1e-3,
        'b) Vab con 20 kΩ [V]': float(vth * 20e3 / (20e3 + rth)),
        'metodo': 'VTh = v + (v/R)·RTh en cada medición: sistema lineal 2×2; luego divisor de tensión.',
    }


def problema_4_86():
    """Caja negra medida con carga variable: (R, V, i) = (2 Ω, 8 V, 1.5 A), (8 Ω, 8 V, 1 A), (14 Ω, 10.5 V, 0.75 A).

    Planteo: V = VTh − RTh·i con las filas de 8 Ω y 14 Ω, que cumplen V = iR. La fila de 2 Ω no lo cumple (2·1.5 =
    3 V); su corriente concuerda con el equivalente hallado, así que el dato erróneo es la tensión.
    """
    a = np.array([[1.0, -1.0], [1.0, -0.75]])
    vth, rth = (float(x) for x in np.linalg.solve(a, np.array([8.0, 10.5])))
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'a) i con 4 Ω [A]': vth / (rth + 4.0),
        'b) p máx [W]': vth**2 / (4.0 * rth),
        'metodo': 'V = VTh − RTh·i con las filas de 8 Ω y 14 Ω; luego i = VTh/(RTh + R) y p = VTh²/(4RTh).',
        'nota': 'La tabla da 8 V para R = 2 Ω, pero con 1.5 A la tensión debe ser 3 V (V = iR); la corriente de esa '
        'fila coincide con el equivalente (18/12 = 1.5 A).',
    }


def problema_4_87():
    """Transductor: fuente Is con Rs en paralelo, medido con un amperímetro de 20 Ω (9.975 mA).

    Planteo: el resistor de 2 kΩ se agrega en serie con el amperímetro, entre los terminales de la fuente y el
    instrumento: i = Is·Rs/(Rs + Rm). Con 20 Ω y con 2020 Ω se obtienen dos ecuaciones en Is y Rs. Si el resistor se
    pusiera en paralelo con el amperímetro, las lecturas darían una Rs negativa.
    """
    i1, i2 = 9.975e-3, 9.876e-3
    rs = (i2 * 2020.0 - i1 * 20.0) / (i1 - i2)
    i_s = i1 * (rs + 20.0) / rs
    return {
        'a) Is [mA]': i_s * 1e3,
        'a) Rs [kΩ]': rs * 1e-3,
        'b) lectura con 4 kΩ [mA]': i_s * rs / (rs + 4020.0) * 1e3,
        'metodo': 'Divisor de corriente Is·Rs/(Rs + Rm) con Rm = 20 Ω y 2020 Ω; luego Rm = 4020 Ω.',
        'nota': 'Se toma el resistor agregado en serie con el amperímetro; en paralelo, los datos llevan a una Rs '
        'negativa.',
    }


def circuito_4_88():
    """Figura 4.144 sin el 2 kΩ, con el nodo inferior derecho como referencia.

    Elementos: 30 kΩ a–l; 4 mA l→a; 20 kΩ b–0; 5 kΩ b–r; 60 V(+r); 10 kΩ l–0.
    """
    return [('R', 'a', 'l', 30e3), ('I', 'l', 'a', 4e-3), ('R', 'b', '0', 20e3), ('R', 'b', 'r', 5e3),
            ('V', 'r', '0', 60.0), ('R', 'l', '0', 10e3)]  # fmt: skip


def problema_4_88():
    """Amperímetro de resistencia Ri en serie con el 2 kΩ entre a y b (figura 4.144), para medir Io."""
    vth, rth = _thevenin(circuito_4_88(), 'a', 'b')
    return {
        'VTh [V]': vth,
        'RTh [kΩ]': rth * 1e-3,
        'a) Io con 500 Ω [mA]': vth / (rth + 2e3 + 500.0) * 1e3,
        'b) Io con 0 Ω [mA]': vth / (rth + 2e3) * 1e3,
        'metodo': 'Thevenin visto por la rama a-b sin el 2 kΩ; Io = VTh/(RTh + 2 kΩ + Ri).',
        'nota': 'Se toma el amperímetro en serie con el 2 kΩ, que es la rama de Io.',
    }


def corrientes_4_89():
    """(Corriente del amperímetro en lugar de RL, corriente del amperímetro tras intercambiarlo con la fuente)."""
    puente = [('R', 't', 'l', 10e3), ('R', 't', 'n', 20e3), ('R', 'l', '0', 12e3), ('R', 'n', '0', 15e3)]
    a = _nodal([*puente, ('V', 't', '0', 12.0), ('V', 'l', 'n', 0.0, 'am')])['i(am)']
    b = _nodal([*puente, ('V', 'l', 'n', 12.0), ('V', 't', '0', 0.0, 'am')])['i(am)']
    return a, b


def problema_4_89():
    """Puente de la figura 4.145 (12 V en la diagonal T–B, RL en la diagonal L–N) con un amperímetro ideal."""
    a, b = corrientes_4_89()
    return {
        'a) lectura [µA]': abs(a) * 1e6,
        'b) lectura [µA]': abs(b) * 1e6,
        'metodo': 'Análisis nodal con el amperímetro como cortocircuito; en b) la fuente va en la diagonal L–N.',
        'nota': 'Las dos lecturas coinciden, como anticipa el teorema de reciprocidad.',
    }


def problema_4_90():
    """Puente de Wheatstone de la figura 4.146: 2 kΩ y 4 kΩ arriba, potenciómetro de 100 Ω y sensor Rx abajo.

    Planteo: en equilibrio 2k/Rp = 4k/Rx, así que la parte del potenciómetro en el brazo es Rp = Rx/2.
    """
    rp = 42.6 * 2e3 / 4e3
    return {
        'R del cursor [Ω]': rp,
        'fracción del recorrido': rp / 100.0,
        'metodo': 'Equilibrio del puente: R1/R2 = R3/Rx; la escala del potenciómetro es lineal.',
    }


def problema_4_91():
    """Puente de la figura 4.147 con un potenciómetro de 50 Ω: en equilibrio Rx = (R3/R1)·Rp, con Rp entre 0 y 50 Ω.

    Planteo: para que Rp = 50 Ω corresponda al extremo del rango, R3/R1 = Rx máx/50.
    """
    return {
        'a) R1 [Ω]': 1000.0,
        'a) R3 [Ω]': 200.0,
        'b) R1 [Ω]': 1000.0,
        'b) R3 [Ω]': 2000.0,
        'metodo': 'Equilibrio: Rx = Rp·R3/R1; R3/R1 = 10/50 en a) y 100/50 en b).',
        'nota': 'Es válido cualquier par con esa razón; se eligió R1 = 1 kΩ.',
    }


def circuito_4_92(r_abajo_derecha=10e3):
    """Figura 4.148: 220 V(+s); 2 kΩ s–T; 3 kΩ T–a; 6 kΩ T–b; 5 kΩ a–0; el resistor de b a tierra (10 kΩ)."""
    return [('V', 's', '0', 220.0), ('R', 's', 't', 2e3), ('R', 't', 'a', 3e3), ('R', 't', 'b', 6e3),
            ('R', 'a', '0', 5e3), ('R', 'b', '0', r_abajo_derecha)]  # fmt: skip


def problema_4_92():
    """Puente de la figura 4.148: equilibrio y, con 18 kΩ en lugar de 10 kΩ, máxima potencia entre a y b."""
    v = _nodal(circuito_4_92())
    vth, rth = _thevenin(circuito_4_92(18e3), 'a', 'b')
    return {
        'equilibrado': 'sí' if abs(v['a'] - v['b']) < 1e-9 else 'no',
        'VTh con 18 kΩ [V]': vth,
        'R [kΩ]': rth * 1e-3,
        'p máx [mW]': vth**2 / (4.0 * rth) * 1e3,
        'metodo': 'Equilibrio: 3k·10k = 6k·5k. Con 18 kΩ, Thevenin entre a y b (el 2 kΩ de la fuente entra en RTh).',
    }


# --- Problemas de mayor extensión ---


def ix_4_93(vs, rs, ro, beta):
    """Corriente ix de la figura 4.149 para valores numéricos."""
    return vs / (rs + (1.0 + beta) * ro)


def problema_4_93():
    """Figura 4.149: vs(+p); Rs p–m (ix); Ro m–0; fuente βix que entra a m.

    Planteo: βix ∥ Ro pasa a una fuente de tensión βixRo en serie con Ro (con el + en m); LTK en el lazo:
    vs = Rs·ix + Ro·ix + βRo·ix.
    """
    return {
        'ix': '$\\dfrac{v_s}{R_s + (1+\\beta)R_o}$',
        'metodo': 'Transformación de la fuente dependiente y LTK en el único lazo.',
    }


def problema_4_94():
    """Atenuador en L (Rs en serie, Rp en derivación) entre un generador de Rg = 100 Ω y la carga.

    Planteo: sin carga, Vo/Vg = Rp/(Rg + Rs + Rp) = 0.125, y la resistencia vista desde la salida
    Rp∥(Rg + Rs) = 100 Ω. De la primera, Rg + Rs = 7Rp; en la segunda, 7Rp/8 = 100 Ω.
    """
    rp = 100.0 * 8.0 / 7.0
    rs = 7.0 * rp - 100.0
    vth = 0.125 * 12.0
    return {
        'a) Rs [Ω]': rs,
        'a) Rp [Ω]': rp,
        'b) i con 50 Ω [mA]': vth / (100.0 + 50.0) * 1e3,
        'metodo': 'Divisor de tensión y resistencia de salida; en b) Thevenin de 1.5 V y 100 Ω con la carga.',
    }


def problema_4_95():
    """Voltímetro de 20 kΩ/V: 4 V en la escala de 10 V (200 kΩ) y 5 V en la de 50 V (1 MΩ).

    Planteo: v = VTh·Rm/(Rm + RTh), o VTh − (v/Rm)·RTh = v, para las dos escalas.
    """
    a = np.array([[1.0, -4.0 / 200e3], [1.0, -5.0 / 1e6]])
    vth, rth = np.linalg.solve(a, np.array([4.0, 5.0]))
    return {
        'VTh [V]': float(vth),
        'RTh [kΩ]': float(rth) * 1e-3,
        'metodo': 'Resistencia del voltímetro = sensibilidad × escala; sistema lineal 2×2 en VTh y RTh.',
    }


def circuito_4_96():
    """Figura 4.151 sin R (que va de 3 a 2), con el terminal 1 como referencia y la batería de 9 V con + en 4.

    Elementos: 10 Ω 3–A; 60 Ω A–C; 10 Ω C–2; 8 Ω A–D; 8 Ω C–1; 10 Ω 4–D; 40 Ω D–1.
    """
    return [('V', '4', '0', 9.0), ('R', '3', 'a', 10.0), ('R', 'a', 'c', 60.0), ('R', 'c', '2', 10.0),
            ('R', 'a', 'd', 8.0), ('R', 'c', '0', 8.0), ('R', '4', 'd', 10.0), ('R', 'd', '0', 40.0)]  # fmt: skip


def problema_4_96():
    """Red resistiva de la figura 4.151 con la batería entre 4 y 1 y la carga R entre 3 y 2 (Vo con + en 3)."""
    vth, rth = _thevenin(circuito_4_96(), '3', '2')
    return {
        'VTh [V]': vth,
        'RTh [Ω]': rth,
        'a) R [Ω]': 1.8 * rth / (vth - 1.8),
        'b) R [Ω]': 0.0,
        'b) i máx [A]': vth / rth,
        'metodo': 'Thevenin entre 3 y 2; a) divisor Vo = VTh·R/(R + RTh) = 1.8 V; b) la corriente VTh/(R + RTh) es '
        'máxima con R = 0.',
    }


def problema_4_97():
    """Amplificador de emisor común de la figura 4.152: divisor de 6 kΩ y 4 kΩ desde 12 V hacia la base B."""
    return {
        'VTh [V]': 12.0 * 4e3 / (6e3 + 4e3),
        'RTh [kΩ]': _par(6e3, 4e3) * 1e-3,
        'metodo': 'Divisor de tensión entre B y E; RTh = 6∥4 kΩ con la fuente de 12 V en corto.',
    }


def circuito_4_98():
    """Puente del problema de práctica 4.18 (figura 4.66), con N como referencia.

    Elementos: 20 Ω T–L, 30 Ω T–N, 60 Ω L–B, 40 Ω B–N, galvanómetro de 14 Ω T–B y 16 V entre L y N.
    """
    return [('V', 'l', '0', 16.0), ('R', 't', 'l', 20.0), ('R', 't', '0', 30.0), ('R', 'l', 'b', 60.0),
            ('R', 'b', '0', 40.0), ('R', 't', 'b', 14.0)]  # fmt: skip


def problema_4_98():
    """Corriente y potencia en el 40 Ω del puente del problema de práctica 4.18."""
    v = _nodal(circuito_4_98())
    i = abs(v['b']) / 40.0
    return {
        'i 40 Ω [A]': i,
        'p 40 Ω [W]': 40.0 * i**2,
        'metodo': 'Análisis nodal en los vértices del galvanómetro (T y B).',
        'nota': 'La figura no marca la polaridad de la batería; se da el módulo de la corriente.',
    }
