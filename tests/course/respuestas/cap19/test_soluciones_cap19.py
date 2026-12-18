"""Pruebas de las soluciones del capítulo 19: completitud, forma y una comprobación independiente de cada problema.

1. Parámetros de una red con circuito: la red se vuelve a escribir a mano como netlist de ngspice y se miden los
   parámetros como los define el libro, con dos ensayos en una sola corrida (dos copias del circuito): una fuente
   de 1 A o de 1 V en un puerto y el otro abierto o en cortocircuito (una fuente de 0 V que mide la corriente).
   Las fuentes de corriente se escriben «I nombre desde hacia», que entrega la corriente al nodo hacia; la corriente
   que entra a la red por el borne + de una fuente de tensión es −i(V). Los circuitos resistivos van con .op; los
   de ca, con un .ac de un solo punto (cuando la figura da reactancias, ω = 1 rad/s: jX → L = X H, −jX → C = 1/X F).
   Las fuentes controladas son E, F, G y H; el transformador ideal, el subcircuito «ideal» (E y F); el amplificador
   operacional ideal, una fuente E de ganancia 10⁹.
2. Parámetros dados: un modelo de la red con fuentes controladas (z con fuentes H, h con H, E y F, …) que se
   termina como pide el enunciado y se resuelve en ngspice, o una ida y vuelta numérica entre conjuntos.
3. Funciones de s: se comparan con el análisis nodal del circuito en varios puntos s complejos.
4. Fórmulas («demuestre»): se comparan con el cálculo numérico de redes al azar.
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap19 as s

RNG = np.random.default_rng(19)
PUNTOS_S = (0.3 + 0.7j, 2j, 1.5, -0.4 + 1.1j)

IDEAL = [
    '.subckt ideal d1 u1 d2 u2 n=1',
    'E1 x u2 d1 u1 {n}',
    'Vm x d2 dc 0',
    'F1 d1 u1 Vm {n}',
    '.ends ideal',
]


def cerca(a, b, rel=1e-6, abs_=1e-9):
    """Igualdad numérica de escalares o matrices complejas."""
    a = np.asarray(a, dtype=complex)
    b = np.asarray(b, dtype=complex)
    return bool(np.allclose(a, b, rtol=rel, atol=abs_))


# --- Netlists de ngspice ---

NODOS = {'R': 2, 'L': 2, 'C': 2, 'V': 2, 'I': 2, 'E': 4, 'G': 4, 'F': 2, 'H': 2}


def renombrar(linea, x):
    """La línea con el sufijo x en su nombre, en sus nodos (salvo 0) y en los elementos que nombra (K, F, H)."""
    partes = linea.split()
    tipo = partes[0][0].upper()
    if tipo == 'K':
        return ' '.join([partes[0] + x, partes[1] + x, partes[2] + x, *partes[3:]])
    if tipo == 'X':
        fin = next(k for k, p in enumerate(partes) if k > 0 and p in ('ideal', 'opamp'))
        nodos = [n if n == '0' else n + x for n in partes[1:fin]]
        return ' '.join([partes[0] + x, *nodos, *partes[fin:]])
    cantidad = NODOS[tipo]
    nodos = [n if n == '0' else n + x for n in partes[1 : 1 + cantidad]]
    resto = partes[1 + cantidad :]
    if tipo in 'FH':
        resto = [resto[0] + x, *resto[1:]]
    return ' '.join([partes[0] + x, *nodos, *resto])


def copia(lineas, x):
    """Una copia de la netlist con todos los nombres sufijados."""
    return [renombrar(linea, x) for linea in lineas]


def correr(spice, tmp_path, nombre, lineas, omega=None):
    """Corre la netlist con .op (omega None) o con un .ac de un punto; devuelve el dict del fixture."""
    if omega is None:
        analisis = '.op'
    else:
        f = omega / (2 * math.pi)
        analisis = f'.ac lin 1 {f!r} {f!r}'
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e12', *IDEAL, *lineas, analisis, '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def tension(r, a, b='0'):
    """Tensión entre dos nodos de un resultado de ngspice."""
    return complex(r.get(a.lower(), 0j)) - complex(r.get(b.lower(), 0j))


def rama(r, nombre):
    """Corriente de rama de una fuente de tensión (de su + a su − por dentro)."""
    return complex(r[f'{nombre.lower()}#branch'])


EXCITACION = {
    'z': (('I', 'abierto'), ('abierto', 'I')),
    'y': (('V', 'corto'), ('corto', 'V')),
    'h': (('I', 'corto'), ('abierto', 'V')),
    'g': (('V', 'abierto'), ('corto', 'I')),
    'T': (('V', 'abierto'), ('V', 'corto')),
    't': (('abierto', 'V'), ('corto', 'V')),
}


def _fuente(valor, ca):
    return f'dc 0 ac {valor}' if ca else f'dc {valor}'


def _puerto(nombre, nodos, modo, ca):
    """Líneas de la excitación de un puerto: 'I' (1 A que entra por +), 'V' (1 V), 'corto' (0 V) o 'abierto'."""
    p, m = nodos
    if modo == 'I':
        return [f'I{nombre} {m} {p} {_fuente(1, ca)}']
    if modo == 'V':
        return [f'V{nombre} {p} {m} {_fuente(1, ca)}']
    if modo == 'corto':
        return [f'V{nombre} {p} {m} dc 0']
    return []


def _medida(r, nombre, nodos, modo):
    """(V, I) de un puerto en una corrida; I entra por el borne +."""
    v = tension(r, *nodos)
    if modo == 'I':
        return v, 1.0
    if modo in ('V', 'corto'):
        return v, -rama(r, f'V{nombre}')
    return v, 0.0


def medir(spice, tmp_path, nombre, lineas, excitaciones, p1=('1', '0'), p2=('2', '0'), omega=None):
    """Corre una copia del circuito por excitación (modo de cada puerto); devuelve (V1, I1, V2, I2) de cada una."""
    ca = omega is not None
    filas = []
    for k, (e1, e2) in enumerate(excitaciones):
        x = f'x{k}'
        n1 = tuple(n if n == '0' else n + x for n in p1)
        n2 = tuple(n if n == '0' else n + x for n in p2)
        filas += copia(lineas, x) + _puerto(f'p1{x}', n1, e1, ca) + _puerto(f'p2{x}', n2, e2, ca)
    r = correr(spice, tmp_path, nombre, filas, omega)
    salida = []
    for k, (e1, e2) in enumerate(excitaciones):
        x = f'x{k}'
        n1 = tuple(n if n == '0' else n + x for n in p1)
        n2 = tuple(n if n == '0' else n + x for n in p2)
        v1, i1 = _medida(r, f'p1{x}', n1, e1)
        v2, i2 = _medida(r, f'p2{x}', n2, e2)
        salida.append((v1, i1, v2, i2))
    return salida


def parametros_spice(spice, tmp_path, nombre, lineas, tipo, p1=('1', '0'), p2=('2', '0'), omega=None):
    """Los cuatro parámetros del conjunto, medidos en ngspice con los dos ensayos de su definición."""
    (v1a, i1a, v2a, i2a), (v1b, i1b, v2b, i2b) = medir(
        spice, tmp_path, nombre, lineas, EXCITACION[tipo], p1, p2, omega
    )
    if tipo == 'z':
        return np.array([[v1a, v1b], [v2a, v2b]])
    if tipo == 'y':
        return np.array([[i1a, i1b], [i2a, i2b]])
    if tipo == 'h':
        return np.array([[v1a, v1b], [i2a, i2b]])
    if tipo == 'g':
        return np.array([[i1a, i1b], [v2a, v2b]])
    if tipo == 'T':
        return np.array([[v1a / v2a, -v1b / i2b], [i1a / v2a, -i1b / i2b]])
    return np.array([[v2a / v1a, -v2b / i1b], [i2a / v1a, -i2b / i1b]])


def de_resultado(resultado, tipo, prefijo='', sufijo=''):
    """La matriz de un conjunto tal como la publica el resultado de un problema."""
    valores = []
    for nombre, unidad in zip(s.NOMBRES[tipo], s.UNIDADES[tipo], strict=True):
        clave = f'{prefijo}{nombre}{sufijo}'
        valores.append(resultado[f'{clave} [{unidad}]' if unidad else clave])
    return np.array(valores, dtype=complex).reshape(2, 2)


def modelo_z(z, x=''):
    """Netlist de una red z real entre (1, 0) y (2, 0): cada puerto, un sensor y dos fuentes H en serie."""
    return [
        f'Vs1{x} 1{x} a{x} dc 0',
        f'Ha{x} a{x} b{x} Vs1{x} {z[0][0]!r}',
        f'Hb{x} b{x} 0 Vs2{x} {z[0][1]!r}',
        f'Vs2{x} 2{x} c{x} dc 0',
        f'Hc{x} c{x} d{x} Vs1{x} {z[1][0]!r}',
        f'Hd{x} d{x} 0 Vs2{x} {z[1][1]!r}',
    ]


def modelo_z4(z, n1, n2, x):
    """Netlist de una red z real con sus dos puertos flotantes (cada puerto, un lazo con un sensor y dos H)."""
    (p1, m1), (p2, m2) = n1, n2
    return [
        f'Vs1{x} {p1} a{x} dc 0',
        f'Ha{x} a{x} b{x} Vs1{x} {z[0][0]!r}',
        f'Hb{x} b{x} {m1} Vs2{x} {z[0][1]!r}',
        f'Vs2{x} {p2} c{x} dc 0',
        f'Hc{x} c{x} d{x} Vs1{x} {z[1][0]!r}',
        f'Hd{x} d{x} {m2} Vs2{x} {z[1][1]!r}',
    ]


def modelo_h(h, n1=('1', '0'), n2=('2', '0'), x=''):
    """Netlist de una red h real: entrada h11·I1 + h12·V2 en serie; salida h21·I1 en paralelo con h22."""
    (p1, m1), (p2, m2) = n1, n2
    return [
        f'Vh{x} {p1} a{x} dc 0',
        f'Hh{x} a{x} b{x} Vh{x} {h[0][0]!r}',
        f'Eh{x} b{x} {m1} {p2} {m2} {h[0][1]!r}',
        f'Fh{x} {p2} {m2} Vh{x} {h[1][0]!r}',
        f'Gh{x} {p2} {m2} {p2} {m2} {h[1][1]!r}',
    ]


def modelo_y(y, n1=('1', '0'), n2=('2', '0'), x=''):
    """Netlist de una red y real: en cada puerto, dos fuentes G en paralelo."""
    (p1, m1), (p2, m2) = n1, n2
    return [
        f'Ga{x} {p1} {m1} {p1} {m1} {y[0][0]!r}',
        f'Gb{x} {p1} {m1} {p2} {m2} {y[0][1]!r}',
        f'Gc{x} {p2} {m2} {p1} {m1} {y[1][0]!r}',
        f'Gd{x} {p2} {m2} {p2} {m2} {y[1][1]!r}',
    ]


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_19_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 100))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_19_{n}')()
    assert resultado['metodo']
    assert [c for c in resultado if c not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave
        if clave not in ('metodo', 'nota'):
            assert '|' not in str(valor), (n, clave)
        valores = valor if isinstance(valor, list) else [valor]
        for x in valores:
            assert not isinstance(x, np.generic), (n, clave)
            if isinstance(x, (float, complex)):
                assert np.isfinite(x), (n, clave)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
            assert not re.search(r'[\x00-\x08\x0b-\x1f]', valor), (n, clave)
            assert not re.search(r'\]\(', valor), (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Las piezas del módulo ---


def test_conversiones_ida_y_vuelta_con_las_formulas_de_la_tabla():
    """Desde z al azar (complejos, no recíprocos), cada conjunto con su fórmula escrita aquí, y de vuelta."""
    for _ in range(5):
        z = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        red = s.Red.de('z', z)
        dz = np.linalg.det(z)
        (z11, z12), (z21, z22) = z
        y = np.array([[z22, -z12], [-z21, z11]]) / dz
        h = np.array([[dz / z22, z12 / z22], [-z21 / z22, 1 / z22]])
        g = np.array([[1 / z11, -z12 / z11], [z21 / z11, dz / z11]])
        t_ = np.array([[z11 / z21, dz / z21], [1 / z21, z22 / z21]])
        tt = np.array([[z22 / z12, dz / z12], [1 / z12, z11 / z12]])
        for tipo, m in (('y', y), ('h', h), ('g', g), ('T', t_), ('t', tt)):
            assert cerca(red.param(tipo), m)
            assert cerca(s.Red.de(tipo, m).param('z'), z)


def test_racional_y_cascada_en_s():
    a = (1 + s.S) / (s.S * (s.S + 2))
    b = s.S / (1 + s.S)
    assert cerca((a * b)(0.7j), 1 / (0.7j + 2))
    assert (a * b).den.order == 1
    t_ = s.cascada_s(s.serie_s(s.S), s.derivacion_s(s.S), s.serie_s(s.S))
    for x in PUNTOS_S:
        m = np.array([[1, x], [0, 1]]) @ np.array([[1, 0], [x, 1]]) @ np.array([[1, x], [0, 1]])
        assert cerca([[e(x) for e in fila] for fila in t_], m)


# --- Sección 19.2: parámetros de impedancia ---


def test_19_1(spice, tmp_path):
    lineas = ['R1 1 a 1', 'R2 a 0 6', 'R3 a 2 4', 'R4 2 0 2']
    z = de_resultado(s.problema_19_1(), 'z')
    assert cerca(parametros_spice(spice, tmp_path, 'p1', lineas, 'z'), z)
    assert cerca(z[0, 1], z[1, 0])


def test_19_2(spice, tmp_path):
    lineas = [
        'Ra 1 a 1',
        'Rb a b 1',
        'Rc b c 1',
        'Rd c 2 1',
        'Re 0 d 1',
        'Rf d e 1',
        'Rg e f 1',
        'Rh f 2m 1',
        'Ri a d 1',
        'Rj b e 1',
        'Rk c f 1',
    ]
    z = de_resultado(s.problema_19_2(), 'z')
    assert cerca(parametros_spice(spice, tmp_path, 'p2', lineas, 'z', p2=('2', '2m')), z)
    assert cerca(z[0, 0], z[1, 1]) and cerca(z[0, 1], z[1, 0])


def test_19_3_y_19_4(spice, tmp_path):
    t3 = ['R1 1 a 4', 'L1 a 0 6', 'C1 a 2 0.1']
    t4 = ['R1 1 0 12', 'L1 1 2 10', 'C1 2 0 0.2']
    assert cerca(parametros_spice(spice, tmp_path, 'p3', t3, 'z', omega=1), de_resultado(s.problema_19_3(), 'z'))
    assert cerca(parametros_spice(spice, tmp_path, 'p4', t4, 'z', omega=1), de_resultado(s.problema_19_4(), 'z'))


def test_19_5_funciones_de_s_contra_el_circuito():
    z = s.z_19_5()
    for x in PUNTOS_S:
        directo = s.red_de(s.circuito_19_5(x)).param('z')
        assert cerca([[e(x) for e in fila] for fila in z], directo)
    texto = s.problema_19_5()['z11(s) [Ω]']
    assert texto == r'$\frac{s^{2} + s + 1}{s^{3} + 2s^{2} + 3s + 1}$'


def test_19_5_en_ngspice(spice, tmp_path):
    lineas = ['R1 1 0 1', 'C1 1 0 1', 'R2 1 a 1', 'L1 a 2 1', 'C2 2 0 1']
    z = s.z_19_5()
    for omega in (0.5, 2.0):
        m = parametros_spice(spice, tmp_path, f'p5w{omega}', lineas, 'z', omega=omega)
        assert cerca(m, [[e(1j * omega) for e in fila] for fila in z])


def test_19_6(spice, tmp_path):
    lineas = ['Vs 1 1s dc 0', 'R1 1s a 5', 'R2 a 0 20', 'R3 a b 10', 'H1 2 b Vs 4']
    z = parametros_spice(spice, tmp_path, 'p6', lineas, 'z')
    assert cerca(z, de_resultado(s.problema_19_6(), 'z'))
    assert not cerca(z[0, 1], z[1, 0])


def test_19_7(spice, tmp_path):
    lineas = ['R1 1 a 20', 'R2 a 0 50', 'R3 a 2 100', 'R4 2 c 60', 'E1 c 0 a 0 -12']
    assert cerca(parametros_spice(spice, tmp_path, 'p7', lineas, 'z'), de_resultado(s.problema_19_7(), 'z'))


def test_19_8(spice, tmp_path):
    lineas = ['C1 1 a 0.5', 'L1 a m 6', 'L2 b m 8', f'K1 L1 L2 {4 / math.sqrt(48)!r}', 'R1 m 0 10', 'R2 b 2 5']
    z = parametros_spice(spice, tmp_path, 'p8', lineas, 'z', omega=1)
    assert cerca(z, de_resultado(s.problema_19_8(), 'z'))


def test_19_9():
    z = de_resultado(s.problema_19_9(), 'z')
    assert cerca(z @ np.array([[0.5, -0.2], [-0.2, 0.4]]), np.eye(2))


def test_19_10(spice, tmp_path):
    a = ['Vs2 2 2s dc 0', 'H1 1 x Vs2 15', 'R1 x a 20', 'R2 a 0 5', 'R3 a 2s 5']
    assert cerca(parametros_spice(spice, tmp_path, 'p10a', a, 'z'), [[25, 20], [5, 10]])
    assert cerca(s.red_de(s.circuito_19_10a()).param('z'), [[25, 20], [5, 10]])
    b = ['R1 1 x 1', 'C1 x a 0.5', 'C2 a 0 1', 'L1 a 2 2']
    for omega in (0.5, 3.0):
        x = 1j * omega
        objetivo = [[1 + 3 / x, 1 / x], [1 / x, 2 * x + 1 / x]]
        assert cerca(parametros_spice(spice, tmp_path, f'p10b{omega}', b, 'z', omega=omega), objetivo)
        assert cerca(s.red_de(s.circuito_19_10b(x)).param('z'), objetivo)


def test_19_11(spice, tmp_path):
    lineas = ['R1 1 x 1', 'L1 x a 5', 'R2 a y 5', 'C1 y 0 0.5', 'R3 a w 3', 'L2 w 2 1']
    objetivo = [[6 + 3j, 5 - 2j], [5 - 2j, 8 - 1j]]
    assert cerca(parametros_spice(spice, tmp_path, 'p11', lineas, 'z', omega=1), objetivo)
    assert cerca(s.red_de(s.circuito_19_11()).param('z'), objetivo)


def test_19_12(spice, tmp_path):
    lineas = [*modelo_z([[10, -6], [-4, 12]]), 'I1 0 f dc 3', 'R1 f 0 4', 'R2 f 1 2', 'R3 2 0 10']
    r = correr(spice, tmp_path, 'p12', lineas)
    res = s.problema_19_12()
    assert res['V1 [V]'] == pytest.approx(tension(r, '1'))
    assert res['V2 [V]'] == pytest.approx(tension(r, '2'))
    assert res['I1 [A]'] == pytest.approx(rama(r, 'Vs1'))
    assert res['I2 [A]'] == pytest.approx(rama(r, 'Vs2'))


def test_19_13(spice, tmp_path):
    lineas = [*modelo_z([[40, 60], [80, 100]]), 'V1 f 0 dc 0 ac 50', 'R1 f 1 10', 'R2 2 g 5', 'L1 g 0 4']
    r = correr(spice, tmp_path, 'p13', lineas, omega=1)
    i2 = rama(r, 'Vs2')
    res = s.problema_19_13()
    assert cerca(res['I2 [A]'], i2)
    assert res['P [W]'] == pytest.approx(abs(i2) ** 2 * 5)


def test_19_14_formulas_de_thevenin():
    for _ in range(5):
        z = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        zs, vs = complex(RNG.normal(), RNG.normal()), complex(RNG.normal(), RNG.normal())
        vth, zth = s.Red.de('z', z).thevenin2(vs, zs)
        assert cerca(zth, z[1, 1] - z[0, 1] * z[1, 0] / (z[0, 0] + zs))
        assert cerca(vth, z[1, 0] * vs / (z[0, 0] + zs))
    assert 'z}_{22}' in s.problema_19_14()['ZTh']


def test_19_15(spice, tmp_path):
    res = s.problema_19_15()
    zl = res['ZL [Ω]']
    lineas = [*modelo_z([[40, 60], [80, 120]]), 'V1 f 0 dc 120', 'R1 f 1 10', f'R2 2 0 {zl!r}']
    r = correr(spice, tmp_path, 'p15', lineas)
    assert res['Pmax [W]'] == pytest.approx(tension(r, '2') ** 2 / zl)
    # Una carga un poco distinta recibe menos potencia.
    red = s.Red.de('z', [[40, 60], [80, 120]])
    for otra in (0.9 * zl, 1.1 * zl):
        assert abs(red.cargada(120, 10, otra)['V2']) ** 2 / otra < res['Pmax [W]']


def test_19_16(spice, tmp_path):
    # z11 = 10, z12 = z21 = j6, z22 = 4 a ω = 2: T de 10 − j6 (10 Ω y 1/12 F), j6 (3 H) y 4 − j6 (4 Ω y 1/12 F).
    lineas = [
        'V1 f 0 dc 0 ac 15',
        'R0 f 1 5',
        'R1 1 x 10',
        f'C1 x a {1 / 12!r}',
        'L1 a 0 3',
        f'C2 a y {1 / 12!r}',
        'R2 y 2 4',
        'L2 2 0 2',
    ]
    r = correr(spice, tmp_path, 'p16', lineas, omega=2)
    res = s.problema_19_16()
    assert cerca(res['Vo [V]'], tension(r, '2'))
    red_t = lineas[2:7]
    assert cerca(parametros_spice(spice, tmp_path, 'p16z', red_t, 'z', omega=2), [[10, 6j], [6j, 4]])
    a, fase = res['vo(t) [V]'].strip('$').split(r'\cos(2t + ')
    assert cerca(float(a), abs(res['Vo [V]']), rel=1e-3)
    assert float(fase.split('^')[0]) == pytest.approx(math.degrees(cmath.phase(res['Vo [V]'])), rel=1e-3)


# --- Sección 19.3: parámetros de admitancia ---


def test_19_17(spice, tmp_path):
    lineas = ['R1 1 2 4', 'R2 0 2m 6', 'R3 1 2m 2', 'R4 0 2 8']
    res = s.problema_19_17()
    assert cerca(parametros_spice(spice, tmp_path, 'p17z', lineas, 'z', p2=('2', '2m')), de_resultado(res, 'z'))
    assert cerca(parametros_spice(spice, tmp_path, 'p17y', lineas, 'y', p2=('2', '2m')), de_resultado(res, 'y'))
    assert cerca(de_resultado(res, 'z') @ de_resultado(res, 'y'), np.eye(2))


def test_19_18(spice, tmp_path):
    lineas = ['R1 1 a 6', 'R2 a 0 6', 'R3 a 2 3', 'R4 2 0 3']
    assert cerca(parametros_spice(spice, tmp_path, 'p18', lineas, 'y'), de_resultado(s.problema_19_18(), 'y'))


def test_19_19(spice, tmp_path):
    y = s.y_19_19()
    for x in PUNTOS_S:
        assert cerca([[e(x) for e in fila] for fila in y], s.red_de(s.circuito_19_19(x)).param('y'))
    lineas = ['C1 1 0 1', 'R1 1 2 1', 'R2 0 2m 1', 'L1 2 2m 1']
    m = parametros_spice(spice, tmp_path, 'p19', lineas, 'y', p2=('2', '2m'), omega=2)
    assert cerca(m, [[e(2j) for e in fila] for fila in y])


def test_19_20(spice, tmp_path):
    lineas = ['R1 1 0 4', 'R2 1 2 2', 'Vx 2 x dc 0', 'R3 x 0 6', 'F1 1 2 Vx 3']
    assert cerca(parametros_spice(spice, tmp_path, 'p20', lineas, 'y'), de_resultado(s.problema_19_20(), 'y'))


def test_19_21_y_19_22(spice, tmp_path):
    l21 = ['R1 1 0 5', 'R2 2 0 10', 'G1 1 2 1 0 0.2']
    l22 = ['R1 1 0 5', 'R2 1 2 5', 'G1 2 0 2 0 0.5', 'R3 2 0 2']
    assert cerca(parametros_spice(spice, tmp_path, 'p21', l21, 'y'), de_resultado(s.problema_19_21(), 'y'))
    assert cerca(parametros_spice(spice, tmp_path, 'p22', l22, 'y'), de_resultado(s.problema_19_22(), 'y'))


def test_19_23(spice, tmp_path):
    y = s.y_19_23()
    for x in PUNTOS_S:
        assert cerca([[e(x) for e in fila] for fila in y], s.red_de(s.circuito_19_23(x)).param('y'))
        c = s.Circuito(x)
        c.fuente_v('Vs', 'f', '0', 2 / x)
        c.r('f', '1', 1)
        c.r('1', '0', 1)
        c.c('1', '2', 1)
        c.r('1', '2', 1)
        c.inductor('L', '2', '0', 1)
        c.r('2', '0', 2)
        assert cerca(s.v2_19_23()(x), c.v(c.resolver(), '2'))
    assert s.problema_19_23()['b) V2(s)'] == r'$\frac{0.8s + 0.8}{s^{2} + 1.8s + 1.2}$'
    # La red cargada en ngspice a ω = 1: V2 = Vs·(0.4j·(j + 1))/(…) con Vs = 1 (sin el factor 2/s).
    lineas = ['V1 f 0 dc 0 ac 1', 'R0 f 1 1', 'R1 1 0 1', 'C1 1 2 1', 'R2 1 2 1', 'L1 2 0 1', 'R3 2 0 2']
    r = correr(spice, tmp_path, 'p23', lineas, omega=1)
    assert cerca(tension(r, '2'), s.v2_19_23()(1j) * 1j / 2)


def test_19_24_y_19_25(spice, tmp_path):
    for n, y in ((24, [[1 / 2, -1 / 4], [-1 / 4, 3 / 8]]), (25, [[1, -0.5], [-0.5, 1.5]])):
        r = getattr(s, f'problema_19_{n}')()
        lineas = [
            f'R1 1 0 {r["R derivación en el puerto 1 [Ω]"]!r}',
            f'R2 1 2 {r["R en serie [Ω]"]!r}',
            f'R3 2 0 {r["R derivación en el puerto 2 [Ω]"]!r}',
        ]
        assert cerca(parametros_spice(spice, tmp_path, f'p{n}', lineas, 'y'), y)


def test_19_26(spice, tmp_path):
    lineas = ['R1 1 a 2', 'R2 a 0 1', 'R3 a 2 4', 'G1 2 a a 0 2']
    assert cerca(parametros_spice(spice, tmp_path, 'p26', lineas, 'y'), de_resultado(s.problema_19_26(), 'y'))


def test_19_27(spice, tmp_path):
    lineas = ['Vs 1 1s dc 0', 'R1 1s a 4', 'E1 a 0 2 0 -0.1', 'F1 2 0 Vs 20', 'R2 2 0 10']
    assert cerca(parametros_spice(spice, tmp_path, 'p27', lineas, 'y'), de_resultado(s.problema_19_27(), 'y'))


def test_19_28(spice, tmp_path):
    lineas = ['I1 0 1 dc 1', 'R1 1 a 1', 'R2 a 0 6', 'R3 a 2 4', 'R4 2 0 2']
    r = correr(spice, tmp_path, 'p28', lineas)
    res = s.problema_19_28()
    assert res['P [W]'] == pytest.approx(tension(r, '2') ** 2 / 2)
    assert res['P por análisis directo [W]'] == pytest.approx(res['P [W]'])


def test_19_29(spice, tmp_path):
    red = ['R1 1 m 3', 'R2 m 0 1', 'R3 m 2 3', 'R4 1 2 3']
    res = s.problema_19_29()
    assert cerca(parametros_spice(spice, tmp_path, 'p29y', red, 'y'), de_resultado(res, 'y'))
    r = correr(spice, tmp_path, 'p29', [*red, 'I1 0 1 dc 10', 'I2 0 2 dc -4'])
    for parte in ('a)', 'b)'):
        assert res[f'{parte} V1 [V]'] == pytest.approx(tension(r, '1'))
        assert res[f'{parte} V2 [V]'] == pytest.approx(tension(r, '2'))


# --- Sección 19.4: parámetros híbridos ---


def test_19_30(spice, tmp_path):
    res = s.problema_19_30()
    a = parametros_spice(spice, tmp_path, 'p30a', ['R1 1 0 60', 'R2 1 2 40'], 'h')
    b = parametros_spice(spice, tmp_path, 'p30b', ['R1 1 2 10', 'R2 2 0 20'], 'h')
    assert cerca(a, de_resultado(res, 'h', 'a) ')) and cerca(b, de_resultado(res, 'h', 'b) '))
    assert cerca(a[0, 1], -a[1, 0]) and cerca(b[0, 1], -b[1, 0])


def test_19_31(spice, tmp_path):
    lineas = ['Vs 1 1s dc 0', 'R1 1s a 1', 'R2 a 0 2', 'R3 a b 2', 'F1 0 b Vs 4', 'R4 b 2 1']
    assert cerca(parametros_spice(spice, tmp_path, 'p31', lineas, 'h'), de_resultado(s.problema_19_31(), 'h'))


def test_19_32(spice, tmp_path):
    h = s.h_19_32()
    g = s.inv2(h)
    for x in PUNTOS_S:
        red = s.red_de(s.circuito_19_32(x))
        assert cerca([[e(x) for e in fila] for fila in h], red.param('h'))
        assert cerca([[e(x) for e in fila] for fila in g], red.param('g'))
    lineas = ['R1 1 x 1', 'L1 x a 1', 'C1 a 0 1', 'L2 a 2 1']
    m = parametros_spice(spice, tmp_path, 'p32', lineas, 'g', omega=0.5)
    assert cerca(m, [[e(0.5j) for e in fila] for fila in g])


def test_19_33(spice, tmp_path):
    lineas = ['R1 1 0 5', 'R2 1 x 4', 'L1 x 2 6', f'C1 2 0 {1 / 3!r}']
    assert cerca(parametros_spice(spice, tmp_path, 'p33', lineas, 'h', omega=1), de_resultado(s.problema_19_33(), 'h'))


def test_19_34(spice, tmp_path):
    lineas = ['R1 1 a 10', 'R2 a 0 100', 'R3 a 2 300', 'R4 c 2 50', 'E1 c 0 a 0 -10']
    res = s.problema_19_34()
    assert cerca(parametros_spice(spice, tmp_path, 'p34h', lineas, 'h'), de_resultado(res, 'h'))
    assert cerca(parametros_spice(spice, tmp_path, 'p34g', lineas, 'g'), de_resultado(res, 'g'))


def test_19_35(spice, tmp_path):
    lineas = ['R1 1 a 1', 'X1 a 0 b 0 ideal n=2', 'R2 b 2 4']
    assert cerca(parametros_spice(spice, tmp_path, 'p35', lineas, 'h'), de_resultado(s.problema_19_35(), 'h'))


def test_19_36(spice, tmp_path):
    lineas = [*modelo_h([[16, 3], [-2, 0.01]]), 'V1 f 0 dc 10', 'R1 f 1 4', 'R2 2 0 25']
    r = correr(spice, tmp_path, 'p36', lineas)
    v1, v2, i1 = tension(r, '1'), tension(r, '2'), rama(r, 'Vh')
    i2 = -v2 / 25
    res = s.problema_19_36()
    assert res['a) V2/V1'] == pytest.approx(v2 / v1)
    assert res['b) I2/I1'] == pytest.approx(i2 / i1)
    assert res['c) I1/V1 [S]'] == pytest.approx(i1 / v1)
    assert res['d) V2/I1 [Ω]'] == pytest.approx(v2 / i1)


def test_19_37(spice, tmp_path):
    lineas = ['R1 1 a 6', 'R2 a 0 6', 'R3 a 2 3', 'R4 2 0 3']
    res = s.problema_19_37()
    assert cerca(parametros_spice(spice, tmp_path, 'p37h', lineas, 'h'), de_resultado(res, 'h'))
    r = correr(spice, tmp_path, 'p37', [*lineas, 'V1 1 0 dc 10', 'R5 2 0 5'])
    assert res['V (5 Ω) [V]'] == pytest.approx(tension(r, '2'))
    assert res['V por análisis directo [V]'] == pytest.approx(tension(r, '2'))


def test_19_38(spice, tmp_path):
    h = [[600, 0.04], [30, 2e-3]]
    entrada = [*modelo_h(h, x='a'), 'Vp 1 0 dc 1', 'RL 2 0 400']
    salida = [*modelo_h(h, n1=('3', '0'), n2=('4', '0'), x='b'), 'Rs 3 0 2000', 'Vq 4 0 dc 1']
    r = correr(spice, tmp_path, 'p38', entrada + salida)
    res = s.problema_19_38()
    assert res['Zent [Ω]'] == pytest.approx(-1 / rama(r, 'Vp'))
    assert res['Zsal [Ω]'] == pytest.approx(-1 / rama(r, 'Vq'))


def test_19_39_y_19_40(spice, tmp_path):
    r1, r2, r3 = 2.0, 3.0, 5.0
    m = parametros_spice(spice, tmp_path, 'p39', [f'R1 1 a {r1}', f'R2 a 0 {r2}', f'R3 a 2 {r3}'], 'g')
    assert cerca(m, s.g_19_39(r1, r2, r3))
    assert s.problema_19_39()['g22 [Ω]'] == r'$R_3 + \frac{R_1 R_2}{R_1 + R_2}$'
    # 19.40 con las mismas fórmulas, en impedancias.
    assert cerca(de_resultado(s.problema_19_40(), 'g'), s.g_19_39(-6j, 12, 10j))
    lineas = [f'C1 1 a {1 / 6!r}', 'R1 a 0 12', 'L1 a 2 10']
    assert cerca(parametros_spice(spice, tmp_path, 'p40', lineas, 'g', omega=1), de_resultado(s.problema_19_40(), 'g'))


def test_19_41_formulas():
    for _ in range(5):
        g = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        zs, zl = complex(*RNG.normal(size=2)), complex(*RNG.normal(size=2))
        x = s.Red.de('g', g).cargada(1.0, zs, zl)
        dg = np.linalg.det(g)
        assert cerca(x['I2'] / x['I1'], -g[1, 0] / (g[0, 0] * zl + dg))
        esperado = g[1, 0] * zl / ((1 + g[0, 0] * zs) * (g[1, 1] + zl) - g[1, 0] * g[0, 1] * zs)
        assert cerca(x['V2'], esperado)


def test_19_42(spice, tmp_path):
    lineas = ['Vs 1 1s dc 0', 'R1 1s a 600', 'E1 a 0 2 0 1e-3', 'F1 2 0 Vs 120', 'R2 2 0 500k']
    h = parametros_spice(spice, tmp_path, 'p42', lineas, 'h')
    assert cerca(h, [[600, 1e-3], [120, 2e-6]])
    assert cerca(s.red_de(s.circuito_19_42()).param('h'), h)


# --- Sección 19.5: parámetros de transmisión ---


def test_19_43(spice, tmp_path):
    assert cerca(parametros_spice(spice, tmp_path, 'p43a', ['R1 1 2 3'], 'T'), [[1, 3], [0, 1]])
    assert cerca(parametros_spice(spice, tmp_path, 'p43b', ['R1 1 2 1n', 'R2 2 0 4'], 'T'), [[1, 1e-9], [0.25, 1]])
    serie = s.Circuito()
    serie.imp('1', '2', 3 + 2j)
    assert cerca(s.red_de(serie.puertos(('1', '0'), ('2', '0'))).param('T'), [[1, 3 + 2j], [0, 1]])
    assert not s.red_de(s.circuito_pi(0, 1 / (3 + 2j), 0)).existe('z')
    assert '\\mathbf{Z}' in s.problema_19_43()['a) matriz T']


def test_19_44(spice, tmp_path):
    lineas = ['C1 1 a 0.1', 'C2 a 2 0.05', 'L1 1 2 15', 'R1 a 0 20']
    t_ = parametros_spice(spice, tmp_path, 'p44', lineas, 'T', omega=1)
    assert cerca(t_, de_resultado(s.problema_19_44(), 'T'))
    assert cerca(np.linalg.det(t_), 1)


def test_19_45(spice, tmp_path):
    t_ = parametros_spice(spice, tmp_path, 'p45', ['C1 1 2 0.5', 'R1 2 0 4'], 'T', omega=1)
    assert cerca(t_, de_resultado(s.problema_19_45(), 'T'))
    assert cerca(t_, np.array([[1, -2j], [0, 1]]) @ np.array([[1, 0], [0.25, 1]]))


def test_19_46(spice, tmp_path):
    lineas = ['R1 1 a 1', 'Vx a x dc 0', 'R2 x 0 2', 'R3 a 2 1', 'F1 0 2 Vx 4']
    assert cerca(parametros_spice(spice, tmp_path, 'p46', lineas, 'T'), de_resultado(s.problema_19_46(), 'T'))


def test_19_47(spice, tmp_path):
    lineas = ['R1 1 a 1', 'R2 a 0 2', 'E1 a 0 a 0 5', 'R3 a 2 6', 'R4 a 2 4']
    z = parametros_spice(spice, tmp_path, 'p47', lineas, 'z')
    assert cerca(z, de_resultado(s.problema_19_47(), 'z'))
    assert cerca(z, [[1, 0], [0, 2.4]])
    assert not s.red_de(s.circuito_19_47()).existe('T')


def test_19_48(spice, tmp_path):
    a, b, c, d = 4, 30, 0.1, 1.5
    z = [[a / c, (a * d - b * c) / c], [1 / c, d / c]]
    lineas = [*modelo_z(z, 'x'), 'Vp1x 1x 0 dc 1', 'Vp2x 2x 0 dc 0', *modelo_z(z, 'y'), 'Vp1y 1y 0 dc 1']
    r = correr(spice, tmp_path, 'p48', lineas)
    res = s.problema_19_48()
    assert res['a) Zent [Ω]'] == pytest.approx(-1 / rama(r, 'Vp1x'))
    assert res['b) Zent [Ω]'] == pytest.approx(-1 / rama(r, 'Vp1y'))


def test_19_49_y_19_50(spice, tmp_path):
    t49, t50 = s.t_19_49(), s.tt_19_50()
    for x in PUNTOS_S:
        assert cerca([[e(x) for e in fila] for fila in t49], s.red_de(s.circuito_19_49(x)).param('T'))
        assert cerca([[e(x) for e in fila] for fila in t50], s.red_de(s.circuito_19_50(x)).param('t'))
    l49 = ['R1 1 0 1', 'C1 1 0 1', 'C2 1 2 1', 'C3 2 0 1', 'R2 2 0 1']
    l50 = ['R1 1 a 2', 'C1 a 0 0.25', 'L1 a 2 1']
    m49 = parametros_spice(spice, tmp_path, 'p49', l49, 'T', omega=2)
    m50 = parametros_spice(spice, tmp_path, 'p50', l50, 't', omega=2)
    assert cerca(m49, [[e(2j) for e in fila] for fila in t49])
    assert cerca(m50, [[e(2j) for e in fila] for fila in t50])


def test_19_51(spice, tmp_path):
    lineas = ['R1 1 a 1', 'L1 a 0 2', 'L2 b 0 1', f'K1 L1 L2 {1 / math.sqrt(2)!r}', f'C1 b 2 {1 / 3!r}']
    t_ = parametros_spice(spice, tmp_path, 'p51', lineas, 't', omega=1)
    assert cerca(t_, de_resultado(s.problema_19_51(), 't'))
    assert cerca(np.linalg.det(t_), 1)


# --- Sección 19.6: relaciones entre parámetros ---


def test_19_52(spice, tmp_path):
    r1, r2, r3 = 2.0, 3.0, 5.0
    lineas = [f'R1 1 a {r1}', f'R2 a 0 {r2}', f'R3 a 2 {r3}']
    h = parametros_spice(spice, tmp_path, 'p52h', lineas, 'h')
    t_ = parametros_spice(spice, tmp_path, 'p52t', lineas, 'T')
    assert cerca(h, s.h_19_52(r1, r2, r3)) and cerca(t_, s.t_19_52(r1, r2, r3))
    # El h11 impreso, con R1 + R3 en el denominador, no coincide.
    assert not cerca(h[0, 0], r1 + r2 * r3 / (r1 + r3))
    assert 'R_2 + R_3' in s.problema_19_52()['a) h11 [Ω]']


def test_19_53_19_54_19_55_formulas():
    for _ in range(5):
        z = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        red = s.Red.de('z', z)
        (a, b), (c, d) = red.param('T')
        assert cerca(z, np.array([[a, a * d - b * c], [1, d]]) / c)
        (y11, y12), (y21, y22) = red.param('y')
        dy = y11 * y22 - y12 * y21
        assert cerca(red.param('T'), -np.array([[y22, 1], [dy, y11]]) / y21)
        dz = np.linalg.det(z)
        assert cerca(red.param('g'), np.array([[1, -z[0, 1]], [z[1, 0], dz]]) / z[0, 0])


def test_19_56(spice, tmp_path):
    lineas = [*modelo_h([[500, 1e-4], [100, 2e-6]]), 'V1 f 0 dc 1', 'R1 f 1 1k', 'R2 2 0 2k']
    r = correr(spice, tmp_path, 'p56', lineas)
    assert s.problema_19_56()['Vo/Vs'] == pytest.approx(tension(r, '2'))


def test_19_57(spice, tmp_path):
    res = s.problema_19_57()
    lineas = modelo_z(de_resultado(res, 'z').real.tolist())
    for tipo in ('T', 'y', 'h', 'g', 't'):
        m = parametros_spice(spice, tmp_path, f'p57{tipo}', lineas, tipo)
        assert cerca(m, [[3, 20], [1, 7]] if tipo == 'T' else de_resultado(res, tipo)), tipo


def test_19_58(spice, tmp_path):
    res = s.problema_19_58()
    lineas = modelo_h([[1, 2], [-2, 0.4]])
    assert cerca(parametros_spice(spice, tmp_path, 'p58y', lineas, 'y'), de_resultado(res, 'y', 'a) '))
    assert cerca(parametros_spice(spice, tmp_path, 'p58t', lineas, 'T'), de_resultado(res, 'T', 'b) '))


def test_19_59(spice, tmp_path):
    res = s.problema_19_59()
    lineas = modelo_z(de_resultado(res, 'z', 'a) ').real.tolist())
    assert cerca(parametros_spice(spice, tmp_path, 'p59g', lineas, 'g'), [[0.06, -0.4], [0.2, 2]])
    for tipo, parte in (('y', 'b) '), ('h', 'c) '), ('T', 'd) ')):
        assert cerca(parametros_spice(spice, tmp_path, f'p59{tipo}', lineas, tipo), de_resultado(res, tipo, parte))


def test_19_60(spice, tmp_path):
    lineas = ['R1 1 x 2k', 'L1 x a 3m', 'R2 a 0 2k', 'R3 a y 3k', 'C1 y 2 1n']
    objetivo = np.array([[4 + 3j, 2], [2, 5 - 1j]]) * 1e3
    assert cerca(parametros_spice(spice, tmp_path, 'p60', lineas, 'z', omega=1e6), objetivo)
    assert cerca(s.red_de(s.circuito_19_60()).param('z'), objetivo)


def test_19_61(spice, tmp_path):
    lineas = ['R1 1 a 1', 'R2 a 2 1', 'R3 a 0 1', 'R4 1 2 1']
    res = s.problema_19_61()
    for tipo, parte in (('z', 'a) '), ('h', 'b) '), ('T', 'c) ')):
        assert cerca(parametros_spice(spice, tmp_path, f'p61{tipo}', lineas, tipo), de_resultado(res, tipo, parte))


def test_19_62(spice, tmp_path):
    lineas = ['R1 1 n 10k', 'R2 n 0 30k', 'E1 o 0 n x 1e9', 'R3 o x 50k', 'R4 x 0 20k', 'R5 o 2 40k']
    res = s.problema_19_62()
    assert cerca(parametros_spice(spice, tmp_path, 'p62z', lineas, 'z'), de_resultado(res, 'z'), abs_=1e-4)
    assert cerca(parametros_spice(spice, tmp_path, 'p62t', lineas, 'T'), de_resultado(res, 'T'))


def test_19_63(spice, tmp_path):
    lineas = ['R1 1 0 4', 'X1 1 0 2 0 ideal n=3', 'R2 2 0 9']
    assert cerca(parametros_spice(spice, tmp_path, 'p63', lineas, 'z'), de_resultado(s.problema_19_63(), 'z'))


def test_19_64(spice, tmp_path):
    lineas = ['R1 1 n 20k', 'C1 n 0 1u', 'R2 n m 10k', 'E1 2 0 0 m 1e9', 'R3 m 2 40k']
    res = s.problema_19_64()
    g = parametros_spice(spice, tmp_path, 'p64', lineas, 'g', omega=1000)
    assert cerca(g, de_resultado(res, 'g'), abs_=1e-7)
    red = s.red_de(s.circuito_19_64())
    assert not red.existe('y') and not red.existe('h')
    assert cerca(red.param('z'), de_resultado(res, 'z'))


# --- Sección 19.7: interconexión de redes ---


def test_19_65(spice, tmp_path):
    # El circuito tal como está dibujado: el lazo une u con los dos extremos del resistor horizontal.
    lineas = ['R1 1 2 2', 'R2 2 u 2', 'Va u l1 dc 0', 'Vb u l2 dc 0', 'R3 l1 l2 1', 'R4 l2 0 1']
    y = parametros_spice(spice, tmp_path, 'p65', lineas, 'y')
    assert cerca(y, de_resultado(s.problema_19_65(), 'y'))
    assert cerca(np.linalg.inv(y), [[5, 3], [3, 3]])
    # La suma de z (conexión en serie ideal) da otra cosa: la condición de puerto no se cumple.
    assert not cerca(np.linalg.inv(y), [[6, 3], [3, 3]])


def test_19_66(spice, tmp_path):
    # Modelo y con los bornes − en r, que baja a tierra por 100 Ω.
    lineas = [*modelo_y([[2e-3, 0], [0, 10e-3]], ('1', 'r'), ('2', 'r')), 'R1 r 0 100']
    lineas += ['V1 f 0 dc 1', 'R0 f 1 60', 'R2 2 0 300']
    r = correr(spice, tmp_path, 'p66', lineas)
    assert s.problema_19_66()['Vo/Vs'] == pytest.approx(tension(r, '2'))


def test_19_67(spice, tmp_path):
    lineas = [linea for k in 'abc' for linea in (f'R1{k} 1 m{k} 30', f'R2{k} m{k} 0 10', f'R3{k} m{k} 2 40')]
    t_ = parametros_spice(spice, tmp_path, 'p67', lineas, 'T')
    assert cerca(t_, de_resultado(s.problema_19_67(), 'T'))
    assert cerca(np.linalg.det(t_), 1)


def test_19_68(spice, tmp_path):
    lineas = ['R1 1 2 2', 'R2 1 0 2', 'R3 2 0 2', 'R4 1 2 1', 'R5 1 0 1', 'R6 2 0 1']
    assert cerca(parametros_spice(spice, tmp_path, 'p68', lineas, 'h'), de_resultado(s.problema_19_68(), 'h'))
    assert cerca(s.red_de(s.circuito_19_68()).param('h'), de_resultado(s.problema_19_68(), 'h'))


def test_19_69(spice, tmp_path):
    y = s.y_19_69()
    for x in PUNTOS_S:
        assert cerca([[e(x) for e in fila] for fila in y], s.red_de(s.circuito_19_69(x)).param('y'))
    lineas = ['R1 1 a 2', 'X1 a 0 b 0 ideal n=0.5', 'C1 b 2 1', 'R2 1 2 2', 'L1 2 0 1']
    m = parametros_spice(spice, tmp_path, 'p69', lineas, 'y', omega=1.5)
    assert cerca(m, [[e(1.5j) for e in fila] for fila in y])


def test_19_70(spice, tmp_path):
    # Dos modelos z flotantes: entradas en paralelo (1, 0), salidas en serie (2, m) y (m, 0).
    lineas = [*modelo_z4([[25, 20], [5, 10]], ('1', '0'), ('2', 'm'), 'a')]
    lineas += modelo_z4([[50, 25], [25, 30]], ('1', '0'), ('m', '0'), 'b')
    g = parametros_spice(spice, tmp_path, 'p70', lineas, 'g')
    assert cerca(g, de_resultado(s.problema_19_70(), 'g'))


def test_19_71(spice, tmp_path):
    lineas = ['R1 1 x 8', 'R2 x 0 10', 'R3 x 2 6', 'R4 1 q 4', 'R5 q 0 5', 'X1 q p 0 2m ideal n=2', 'R6 p 0 2']
    z = parametros_spice(spice, tmp_path, 'p71', lineas, 'z', p2=('2', '2m'))
    assert cerca(z, de_resultado(s.problema_19_71(), 'z'))
    assert cerca(s.red_de(s.circuito_19_71()).param('z'), z)


def test_19_72(spice, tmp_path):
    # Entradas en serie (1, m) y (m, 0); salidas en paralelo (2, 0).
    lineas = [*modelo_h([[25, 4], [-4, 1]], ('1', 'm'), ('2', '0'), 'a')]
    lineas += modelo_h([[16, 1], [-1, 0.5]], ('m', '0'), ('2', '0'), 'b')
    assert cerca(parametros_spice(spice, tmp_path, 'p72', lineas, 'z'), de_resultado(s.problema_19_72(), 'z'))


def test_19_73(spice, tmp_path):
    lineas = []
    nodos = ['1', 'n1', 'n2', '2']
    for k in range(3):
        a, b = nodos[k], nodos[k + 1]
        lineas += [f'Vi{k} {a} e{k} dc 0', f'Ra{k} e{k} a{k} 5', f'Rb{k} a{k} 0 20', f'Rc{k} a{k} b{k} 10']
        lineas.append(f'H{k} {b} b{k} Vi{k} 4')
    z = parametros_spice(spice, tmp_path, 'p73', lineas, 'z')
    assert cerca(z, de_resultado(s.problema_19_73(), 'z'))
    assert cerca(s.red_de(s.circuito_19_73()).param('z'), z)


def test_19_74(spice, tmp_path):
    t_ = s.t_19_74()
    for x in PUNTOS_S:
        assert cerca([[e(x) for e in fila] for fila in t_], s.red_de(s.circuito_19_74(x)).param('T'))
    lineas = ['R1 1 0 1', 'L1 1 a 1', 'C1 a 0 1', 'L2 a 2 1', 'R2 2 0 1', 'C2 2 0 1']
    m = parametros_spice(spice, tmp_path, 'p74', lineas, 'T', omega=0.7)
    assert cerca(m, [[e(0.7j) for e in fila] for fila in t_])


def test_19_75(spice, tmp_path):
    # Na (modelo z) en cascada con Nb (modelo y), con fuente ideal de 1 V y carga de 2 Ω.
    red = [*modelo_z4([[8, 6], [4, 5]], ('1', '0'), ('m', '0'), 'a'), *modelo_y([[8, -4], [2, 10]], ('m', '0'))]
    res = s.problema_19_75()
    assert cerca(parametros_spice(spice, tmp_path, 'p75y', red, 'y'), de_resultado(res, 'y', 'a) '))
    r = correr(spice, tmp_path, 'p75', [*red, 'V1 1 0 dc 1', 'RL 2 0 2'])
    assert res['b) Vo/Vi'] == pytest.approx(tension(r, '2'))


# --- Sección 19.8: con el simulador ---


def test_19_76(spice, tmp_path):
    pares = [
        ('1', '0', 6),
        ('1', 'a', 1),
        ('a', 'b', 4),
        ('b', 'c', 4),
        ('c', '2', 1),
        ('2', '0', 6),
        ('a', 'c', 8),
        ('a', 'm', 10),
        ('b', 'm', 10),
        ('c', 'm', 10),
        ('m', '0', 2),
    ]
    lineas = [f'R{k} {a} {b} {r}' for k, (a, b, r) in enumerate(pares)]
    z = parametros_spice(spice, tmp_path, 'p76', lineas, 'z')
    assert cerca(z, de_resultado(s.problema_19_76(), 'z'))
    assert cerca(z[0, 0], z[1, 1]) and cerca(z[0, 1], z[1, 0])


def test_19_77(spice, tmp_path):
    lineas = ['C1 1 l 1', 'R1 1 r 1', 'R2 l 0 2', 'L1 r 0 1']
    h = parametros_spice(spice, tmp_path, 'p77', lineas, 'h', p2=('l', 'r'), omega=1)
    assert cerca(h, de_resultado(s.problema_19_77(), 'h'))


def test_19_78(spice, tmp_path):
    lineas = ['R1 1 a 4', 'R2 a 2 4', 'C1 a 0 0.125', 'L1 1 2 1']
    assert cerca(parametros_spice(spice, tmp_path, 'p78', lineas, 'h', omega=4), de_resultado(s.problema_19_78(), 'h'))


def test_19_79(spice, tmp_path):
    lineas = ['R1 1 a 1', 'L1 a 0 2', 'R2 a b 2', 'C1 b 2 0.25', 'R3 2 0 4']
    assert cerca(parametros_spice(spice, tmp_path, 'p79', lineas, 'z', omega=2), de_resultado(s.problema_19_79(), 'z'))


def test_19_80_a_19_83_repiten_problemas_anteriores(spice, tmp_path):
    assert cerca(de_resultado(s.problema_19_80(), 'z'), de_resultado(s.problema_19_7(), 'z'))
    assert cerca(de_resultado(s.problema_19_81(), 'y'), de_resultado(s.problema_19_26(), 'y'))
    assert cerca(de_resultado(s.problema_19_82(), 'h'), de_resultado(s.problema_19_31(), 'h'))
    assert cerca(de_resultado(s.problema_19_83(), 'z'), de_resultado(s.problema_19_47(), 'z'))
    # 19.83: con 1 V en la entrada y la salida abierta, la salida queda en 0 V (A = V1/V2 no existe).
    lineas = ['R1 1 a 1', 'R2 a 0 2', 'E1 a 0 a 0 5', 'R3 a 2 6', 'R4 a 2 4']
    (v1, _, v2, _), _ = medir(spice, tmp_path, 'p83', lineas, EXCITACION['T'])
    assert v1 == pytest.approx(1) and abs(v2) < 1e-9


def test_19_84(spice, tmp_path):
    lineas = ['R1 1 0 2', 'R2 1 m 1', 'R3 m 2 1', 'R4 1 2 1', 'G1 m 0 1 2 0.5', 'R5 2 0 2']
    assert cerca(parametros_spice(spice, tmp_path, 'p84', lineas, 'T'), de_resultado(s.problema_19_84(), 'T'))


def test_19_85(spice, tmp_path):
    lineas = ['L1 1 0 1', 'R1 1 a 1', 'C1 a 0 1', 'L2 a 2 1', 'C2 2 0 1', 'R2 1 2 1']
    t_ = parametros_spice(spice, tmp_path, 'p85', lineas, 'T', omega=1)
    assert cerca(t_, de_resultado(s.problema_19_85(), 'T'))
    assert cerca(np.linalg.det(t_), 1)


def test_19_86(spice, tmp_path):
    lineas = ['Vx 1 1s dc 0', 'R1 1s 0 1', 'R2 1s a 2', 'R3 a 2 3', 'F1 0 2 Vx 5']
    assert cerca(parametros_spice(spice, tmp_path, 'p86', lineas, 'g'), de_resultado(s.problema_19_86(), 'g'))


def test_19_87(spice, tmp_path):
    lineas = ['R1 1 a 1', 'C1 a 0 0.5', 'R2 a b 1', 'L1 a b 2', 'C2 b 0 0.5', 'R3 b 2 1']
    t_ = parametros_spice(spice, tmp_path, 'p87', lineas, 't', omega=1)
    assert cerca(t_, de_resultado(s.problema_19_87(), 't'))
    assert cerca(np.linalg.det(t_), 1)


# --- Sección 19.9: aplicaciones ---


def test_19_88_formulas_con_y():
    for _ in range(5):
        y = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        yl, ys = complex(*RNG.normal(size=2)), complex(*RNG.normal(size=2))
        red = s.Red.de('y', y)
        dy = np.linalg.det(y)
        x = red.cargada(1.0, 0.0, 1 / yl)
        assert cerca(x['V1'] / x['I1'], (y[1, 1] + yl) / (dy + y[0, 0] * yl))
        assert cerca(x['I2'] / x['I1'], y[1, 0] * yl / (dy + y[0, 0] * yl))
        assert cerca(x['V2'] / x['V1'], -y[1, 0] / (y[1, 1] + yl))
        assert cerca(red.thevenin2(0.0, 1 / ys)[1], (y[0, 0] + ys) / (dy + y[1, 1] * ys))


def amplificador_spice(spice, tmp_path, nombre, red, vs, rs, rl):
    """Una red (líneas entre 1, 2 y 0, con el sensor Vh de I1) con fuente y carga, y una copia para Zsal."""
    cargada = [*red, f'Vf f 0 dc {vs!r}', f'Rs f 1 {rs!r}', f'RL 2 0 {rl!r}']
    salida = [*copia(red, 'q'), f'Rsq 1q 0 {rs!r}', 'Vtq 2q 0 dc 1']
    r = correr(spice, tmp_path, nombre, cargada + salida)
    v1, v2, i1 = tension(r, '1'), tension(r, '2'), rama(r, 'Vh')
    return {'V1': v1, 'V2': v2, 'I1': i1, 'I2': -v2 / rl, 'Zsal': -1 / rama(r, 'Vtq')}


def test_19_89(spice, tmp_path):
    x = amplificador_spice(spice, tmp_path, 'p89', modelo_h([[2640, 2.6e-4], [72, 16e-6]]), 1.0, 1e-9, 100e3)
    res = s.problema_19_89()
    assert res['Av'] == pytest.approx(x['V2'] / x['V1'])
    assert res['ganancia [dB]'] == pytest.approx(20 * math.log10(abs(x['V2'] / x['V1'])))


def test_19_90(spice, tmp_path):
    res = s.problema_19_90()
    rl = res['a) RL [Ω]']
    x = amplificador_spice(spice, tmp_path, 'p90', modelo_h([[2e3, 1e-4], [120, 20e-6]]), 4e-3, 600.0, rl)
    assert x['V1'] / x['I1'] == pytest.approx(1500)
    assert res['b) Av'] == pytest.approx(x['V2'] / x['V1'])
    assert res['b) Ai'] == pytest.approx(x['I2'] / x['I1'])
    assert res['b) Zsal [Ω]'] == pytest.approx(x['Zsal'])
    assert res['c) Vcarga [V]'] == pytest.approx(x['V2'])


def test_19_91(spice, tmp_path):
    x = amplificador_spice(spice, tmp_path, 'p91', modelo_h([[1.2e3, 1.5e-4], [80, 20e-6]]), 1.0, 2e3, 2.4e3)
    res = s.problema_19_91()
    assert res['a) Av = Vo/Vs'] == pytest.approx(x['V2'])
    assert res['b) Ai = Io/Ii'] == pytest.approx(-x['I2'] / x['I1'])
    assert res['c) Zent [Ω]'] == pytest.approx(x['V1'] / x['I1'])
    assert res['d) Zsal [Ω]'] == pytest.approx(x['Zsal'])


def transistor_re(hie, hre, hfe, hoe, re):
    """Modelo h del transistor entre b (= 1), c (= 2) y e, con RE de e a tierra; Vh mide la corriente de base."""
    return ['Vh 1 b1 dc 0', f'Rh b1 x {hie!r}', f'Eh x e 2 e {hre!r}', f'Fh 2 e Vh {hfe!r}', f'Gh 2 e 2 e {hoe!r}']


@pytest.mark.parametrize(
    ('n', 'datos'),
    [(92, (4e3, 1e-4, 100, 30e-6, 1.2e3, 240, 4e3)), (93, (2e3, 2.5e-4, 150, 10e-6, 1e3, 200, 3.8e3))],
)
def test_19_92_y_19_93(spice, tmp_path, n, datos):
    hie, hre, hfe, hoe, rs, re_, rc = datos
    red = [*transistor_re(hie, hre, hfe, hoe, re_), f'RE e 0 {re_!r}']
    x = amplificador_spice(spice, tmp_path, f'p{n}', red, 1.0, rs, rc)
    res = getattr(s, f'problema_19_{n}')()
    assert res['Av = Vc/Vb'] == pytest.approx(x['V2'] / x['V1'])
    assert res['Ai = Ic/Ib'] == pytest.approx(x['I2'] / x['I1'])
    assert res['Zent [Ω]'] == pytest.approx(x['V1'] / x['I1'])
    assert res['Zsal [Ω]'] == pytest.approx(x['Zsal'], rel=1e-5)
    assert res['Vo/Vs'] == pytest.approx(x['V2'])


def test_19_94(spice, tmp_path):
    h = [[200, 0], [100, 1e-6]]
    lineas = [*modelo_h(h, ('1', '0'), ('m', '0'), 'a'), *modelo_h(h, ('m', '0'), ('2', '0'), 'b')]
    lineas += ['Vf 1 0 dc 1', 'RL 2 0 4k']
    r = correr(spice, tmp_path, 'p94', lineas)
    res = s.problema_19_94()
    assert res['Av'] == pytest.approx(tension(r, '2'))
    assert res['Zent [Ω]'] == pytest.approx(-1 / rama(r, 'Vf'))


def test_19_95(spice, tmp_path):
    t_ = s.t_19_95()
    for x in PUNTOS_S:
        assert cerca((t_[0][0] / t_[0][1])(x), np.polyval([1, 0, 5, 0], x) / np.polyval([1, 0, 10, 0, 8], x))
    r = s.problema_19_95()
    assert r['C en serie junto al puerto 1 [F]'] == pytest.approx(17 / 40)
    assert r['L en serie [H]'] == pytest.approx(25 / 17)
    # y22 en ngspice: puerto 1 en corto, 1 V en el puerto 2.
    lineas = [
        f'C4 0 n {r["C en serie junto al puerto 1 [F]"]!r}',
        f'L3 n m {r["L en serie [H]"]!r}',
        f'C2 m 0 {r["C en derivación [F]"]!r}',
        f'L1 m 2 {r["L junto al puerto 2 [H]"]!r}',
        'Vp 2 0 dc 0 ac 1',
    ]
    for omega in (0.5, 2.0):
        res = correr(spice, tmp_path, f'p95w{omega}', lineas, omega)
        x = 1j * omega
        assert cerca(-rama(res, 'Vp'), np.polyval([1, 0, 5, 0], x) / np.polyval([1, 0, 10, 0, 8], x))


def test_19_96_y_19_97(spice, tmp_path):
    t96, t97 = s.t_19_96(), s.t_19_97()
    for x in PUNTOS_S:
        assert cerca(1 / (t96[0][0] + t96[0][1])(x), 1 / np.polyval(s.BUTTERWORTH_4, x))
        assert cerca(1 / (t97[0][0] + t97[0][1])(x), x**3 / np.polyval([1, 6, 12, 24], x))
    r96, r97 = s.problema_19_96(), s.problema_19_97()
    l96 = [
        'V1 1 0 dc 0 ac 1',
        f'L1 1 a {r96["L1 (serie, junto a la fuente) [H]"]!r}',
        f'C2 a 0 {r96["C2 (derivación) [F]"]!r}',
        f'L3 a 2 {r96["L3 (serie) [H]"]!r}',
        f'C4 2 0 {r96["C4 (derivación, junto a la carga) [F]"]!r}',
        'R1 2 0 1',
    ]
    l97 = ['V1 1 0 dc 0 ac 1', f'C1 1 a {r97["C1 [F]"]!r}', f'L2 a 0 {r97["L2 [H]"]!r}', f'C3 a 2 {r97["C3 [F]"]!r}']
    l97.append('R1 2 0 1')
    for omega in (0.7, 1.0, 3.0):
        x = 1j * omega
        assert cerca(
            tension(correr(spice, tmp_path, f'p96w{omega}', l96, omega), '2'), 1 / np.polyval(s.BUTTERWORTH_4, x)
        )
        assert cerca(
            tension(correr(spice, tmp_path, f'p97w{omega}', l97, omega), '2'), x**3 / np.polyval([1, 6, 12, 24], x)
        )
    # A ω = 1 el Butterworth está 3 dB abajo.
    assert abs(1 / np.polyval(s.BUTTERWORTH_4, 1j)) == pytest.approx(1 / math.sqrt(2), rel=1e-3)


def test_19_98(spice, tmp_path):
    h = [[2e3, 0.004], [200, 500e-6]]
    res = s.problema_19_98()
    lineas = [*modelo_h(h, ('1', '0'), ('m', '0'), 'a'), *modelo_h(h, ('m', '0'), ('2', '0'), 'b')]
    lineas += [f'Vf f 0 dc {res["Vs [V]"]!r}', 'Rs f 1 1', 'RL 2 0 20k']
    r = correr(spice, tmp_path, 'p98', lineas)
    assert tension(r, '2') == pytest.approx(16)


# --- Problemas de mayor extensión ---


def test_19_99_equivalencia_t_pi():
    for _ in range(5):
        za, zb, zc = (complex(*RNG.uniform(0.5, 3, size=2)) for _ in range(3))
        suma = za + zb + zc
        z1, z2, z3 = zb * zc / suma, za * zb / suma, zc * za / suma
        pi = s.red_de(s.circuito_pi(1 / zc, 1 / zb, 1 / za)).param('z')
        t_ = s.red_de(s.circuito_t(z1, z3, z2).puertos(('1', '0'), ('2', '0'))).param('z')
        assert cerca(pi, t_)
        n = z1 * z2 + z2 * z3 + z3 * z1
        assert cerca([n / z1, n / z3, n / z2], [za, zb, zc])
    assert 'Z}_b\\mathbf{Z}_c' in s.problema_19_99()['Δ → Y (9.68)']
