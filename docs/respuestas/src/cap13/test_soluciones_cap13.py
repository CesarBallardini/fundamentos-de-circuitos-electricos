"""Pruebas de las soluciones del capítulo 13: completitud, forma y una comprobación independiente de cada problema.

1. Circuitos acoplados: cada uno se vuelve a escribir a mano como netlist de ngspice, con líneas L y K (el primer nodo
   de cada L es el borne con punto). Cuando la figura da reactancias, se usa ω = 1 rad/s (jX → L = X H, −jX →
   C = 1/X F, jXm → K = Xm/√(X1X2)). Un análisis .ac de un solo punto devuelve tensiones de nodo y corrientes de
   rama, que se comparan con el análisis nodal del módulo.
2. Transformadores ideales: el subcircuito «ideal» con una fuente E (V2 = n·V1) y una fuente F (I1 = n·I2), exacto,
   sin la aproximación de k cercano a 1; los puntos son el primer borne de cada par.
3. Energía: además de la cuenta con las corrientes de ngspice, se verifica que la matriz de inductancias es
   semidefinida positiva (k ≤ 1), de modo que w ≥ 0 en cualquier instante.
4. Fórmulas y datos de placa: se recalculan por otro camino (balance de potencia, relaciones √3, sumas de tensiones,
   optimización numérica).
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap13 as s
from scipy.optimize import minimize, minimize_scalar

RAIZ3 = math.sqrt(3)

IDEAL = [
    '.subckt ideal d1 u1 d2 u2 n=1',
    'E1 x u2 d1 u1 {n}',
    'Vm x d2 dc 0',
    'F1 d1 u1 Vm {n}',
    '.ends ideal',
]


def ang(modulo, angulo_grados):
    """Fasor en forma exponencial (repetido aquí para no depender del módulo)."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def aprox(x, rel=1e-6, abs=1e-9):
    """Tolerancia de las simulaciones de ngspice y de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


def k(m, l1, l2):
    """Coeficiente de acoplamiento con tantos dígitos como pide ngspice."""
    return repr(m / math.sqrt(l1 * l2))


def fuente(nombre, a, b, valor):
    """Fuente independiente de ca (V o I según la primera letra) con el fasor complejo dado."""
    valor = complex(valor)
    return f'{nombre} {a} {b} dc 0 ac {abs(valor)!r} {math.degrees(cmath.phase(valor))!r}'


def ac(spice, tmp_path, nombre, lineas, omega=1.0):
    """Corre un .ac de un punto a la pulsación dada; devuelve las tensiones de nodo y corrientes de rama."""
    f = omega / (2 * math.pi)
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e12', *IDEAL, *lineas, f'.ac lin 1 {f!r} {f!r}', '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def v(r, a, b='0'):
    """Tensión entre dos nodos de un resultado de ngspice."""
    return r.get(a.lower(), 0j) - r.get(b.lower(), 0j)


def i(r, nombre):
    """Corriente de rama de una fuente de tensión o de una bobina (del primer nodo al segundo, por dentro)."""
    return r[f'{nombre.lower()}#branch']


def zin(r, fuente_prueba):
    """Impedancia vista por una fuente de prueba de 1 V: 1/I, con I la corriente que sale por su +."""
    return -1 / i(r, fuente_prueba)


def semidefinida(matriz):
    """Si la matriz simétrica de inductancias es semidefinida positiva (energía nunca negativa)."""
    return bool(np.all(np.linalg.eigvalsh(np.asarray(matriz, dtype=float)) >= -1e-12))


NODOS = {'R': 2, 'L': 2, 'C': 2, 'V': 2, 'I': 2, 'E': 4, 'G': 4, 'F': 2, 'H': 2}


def renombrar(linea, x):
    """La línea con el sufijo x en su nombre, en sus nodos (salvo 0) y en los elementos que nombra (K, F, H)."""
    partes = linea.split()
    tipo = partes[0][0].upper()
    if tipo == 'K':
        return ' '.join([partes[0] + x, partes[1] + x, partes[2] + x, *partes[3:]])
    if tipo == 'X':
        fin = partes.index('ideal')
        nodos = [n if n == '0' else n + x for n in partes[1:fin]]
        return ' '.join([partes[0] + x, *nodos, *partes[fin:]])
    cantidad = NODOS[tipo]
    nodos = [n if n == '0' else n + x for n in partes[1 : 1 + cantidad]]
    resto = partes[1 + cantidad :]
    if tipo in 'FH':
        resto = [resto[0] + x, *resto[1:]]
    return ' '.join([partes[0] + x, *nodos, *resto])


def copia(lineas, x):
    """Una copia de la netlist con todos los nombres sufijados, para correr varios circuitos en una sola netlist."""
    return [renombrar(linea, x) for linea in lineas]


def thevenin_spice(spice, tmp_path, nombre, lineas, a, b='0', omega=1.0):
    """VTh y ZTh entre a y b: una copia en vacío y otra con un cortocircuito de 0 V, en una sola corrida."""
    r = ac(spice, tmp_path, nombre, copia(lineas, 'o') + copia([*lineas, f'Vcc {a} {b} 0'], 'c'), omega)
    vth = v(r, a + 'o', b if b == '0' else b + 'o')
    return vth, vth / i(r, 'vccc')


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_13_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 96))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_13_{n}')()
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
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


FORMULA = re.compile(r'^\$(?P<a>[\d.]+)\\cos\((?P<w>[\d.]+)t(?: (?P<s>[+-]) (?P<p>[\d.]+)\^\\circ)?\)\$$')


def fasor_de(texto):
    """El fasor de pico de una fórmula «A\\cos(Wt ± P^\\circ)» y su pulsación."""
    m = FORMULA.match(texto)
    assert m, texto
    fase = float(m['p'] or 0) * (-1 if m['s'] == '-' else 1)
    return ang(float(m['a']), fase), float(m['w'])


def test_formulas_del_tiempo_coinciden_con_los_fasores():
    for r, clave, fasor_clave in (
        (s.problema_13_6(), 'i1(t) [A]', 'I1 [A]'),
        (s.problema_13_8(), 'v(t) [V]', 'V [V]'),
        (s.problema_13_11(), 'ix(t) [A]', 'Ix [A]'),
        (s.problema_13_24(), 'vo(t) [V]', 'Vo [V]'),
        (s.problema_13_47(), 'v(t) [V]', 'V [V]'),
    ):
        x, _ = fasor_de(r[clave])
        assert x == pytest.approx(r[fasor_clave], rel=1e-3)


# --- Sección 13.2: inductancia mutua ---


def test_13_1_y_13_2(spice, tmp_path):
    lineas = [
        'V1 a 0 dc 0 ac 1',
        'L6 a b 6',
        'L8 c b 8',
        'L10 c 0 10',
        f'K1 L6 L8 {k(4, 6, 8)}',
        f'K2 L8 L10 {k(5, 8, 10)}',
        f'K3 L6 L10 {k(2, 6, 10)}',
        'V2 p 0 dc 0 ac 1',
        'L10b p q 10',
        'L12 q r 12',
        'L8b 0 r 8',
        f'K4 L10b L12 {k(6, 10, 12)}',
        f'K5 L12 L8b {k(6, 12, 8)}',
        f'K6 L10b L8b {k(4, 10, 8)}',
    ]
    r = ac(spice, tmp_path, 'p131', lineas)
    assert s.problema_13_1()['L [H]'] == aprox(zin(r, 'V1').imag)
    assert s.problema_13_2()['L [H]'] == aprox(zin(r, 'V2').imag)


def test_13_3():
    r = s.problema_13_3()
    l1, l2, m = r['L1 [H]'], r['L2 [H]'], r['M [H]']
    assert l1 + l2 + 2 * m == aprox(0.25) and l1 + l2 - 2 * m == aprox(0.15) and l1 == aprox(3 * l2)
    assert r['k'] == aprox(m / math.sqrt(l1 * l2))


def test_13_4_y_13_5(spice, tmp_path):
    l1, l2, m = 3.0, 5.0, 1.0
    la, lb = 25e-3, 60e-3
    lineas = [
        'Va a 0 dc 0 ac 1',
        'La1 a b 3',
        'La2 b 0 5',
        f'Ka La1 La2 {k(m, l1, l2)}',
        'Vb c 0 dc 0 ac 1',
        'Rb c c1 1e-9',
        'Lb1 c1 0 3',
        'Lb2 c1 0 5',
        f'Kb Lb1 Lb2 {k(m, l1, l2)}',
        'Vc d 0 dc 0 ac 1',
        'Lc1 d e 25m',
        'Lc2 e 0 60m',
        'Kc Lc1 Lc2 0.5',
        'Vd f 0 dc 0 ac 1',
        'Rd f f1 1e-9',
        'Ld1 f1 0 25m',
        'Ld2 f1 0 60m',
        'Kd Ld1 Ld2 0.5',
    ]
    r = ac(spice, tmp_path, 'p134', lineas)
    assert zin(r, 'Va').imag == aprox(l1 + l2 + 2 * m)
    assert zin(r, 'Vb').imag == aprox((l1 * l2 - m**2) / (l1 + l2 - 2 * m), rel=1e-6)
    assert s.problema_13_4()['Leq a) [H]'] == '$L_1 + L_2 + 2M$'
    r5 = s.problema_13_5()
    assert r5['Leq serie [H]'] == aprox(zin(r, 'Vc').imag)
    assert r5['Leq paralelo [H]'] == aprox(zin(r, 'Vd').imag, rel=1e-6)
    assert r5['M [H]'] == aprox(0.5 * math.sqrt(la * lb))


def test_13_6(spice, tmp_path):
    lineas = [
        'V1 a 0 dc 0 ac 10',
        'Ra a a1 1e-9',
        'L1 a1 0 40m',
        'L2 0 b 5m',
        'K12 L1 L2 0.6',
        'I2 0 b dc 0 ac 2 -90',
    ]
    r = ac(spice, tmp_path, 'p136', lineas, 2000)
    res = s.problema_13_6()
    assert res['I1 [A]'] == aprox(i(r, 'L1'), rel=1e-6)
    assert res['V2 [V]'] == aprox(v(r, 'b'), rel=1e-6)


def test_13_7(spice, tmp_path):
    lineas = [
        'Vs a 0 dc 0 ac 12',
        'R2 a b 2',
        'L1 b 0 6',
        'L2 0 c 4',
        f'K12 L1 L2 {k(1, 6, 4)}',
        'R1 c d 1',
        'C1 d e 1',
        'Ro e 0 1',
    ]
    r = ac(spice, tmp_path, 'p137', lineas)
    assert s.problema_13_7()['Vo [V]'] == aprox(v(r, 'e'))


def test_13_8(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 2', 'R4 a b 4', 'L1 b 0 2', 'L2 c 0 1', f'K12 L1 L2 {k(1, 2, 1)}', 'R2 c 0 2']
    r = ac(spice, tmp_path, 'p138', lineas, 4)
    assert s.problema_13_8()['V [V]'] == aprox(v(r, 'c'))


def test_13_9(spice, tmp_path):
    lineas = [
        fuente('Vs', 'a', '0', ang(8, 30)),
        'R1 a b 2',
        'L1 0 b 4',
        'L2 g c 4',
        f'K12 L1 L2 {k(1, 4, 4)}',
        'R2 c d 2',
        'C1 d g 1',
        'Is g d dc 0 ac 2',
        'Rg g 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p139', lineas)
    assert s.problema_13_9()['Vx [V]'] == aprox(v(r, 'c', 'd'))


def test_13_10(spice, tmp_path):
    lineas = ['Vs a 0 dc 0 ac 24', 'Ra a a1 1e-9', 'L1 a1 0 2', 'L2 b 0 2', 'K12 L1 L2 0.25', 'C1 b 0 0.5']
    r = ac(spice, tmp_path, 'p1310', lineas, 2)
    assert s.problema_13_10()['Vo [V]'] == aprox(v(r, 'b'), rel=1e-6)


def test_13_11(spice, tmp_path):
    lineas = [
        'Is 0 a dc 0 ac 4',
        'R200 a 0 200',
        'L1 a b 0.8',
        'L2 0 b 1.2',
        f'K12 L1 L2 {k(0.6, 0.8, 1.2)}',
        'C1 b c 12u',
        'R150 c d 150',
        fuente('Vs', 'd', '0', ang(110, 30)),
    ]
    r = ac(spice, tmp_path, 'p1311', lineas, 600)
    assert s.problema_13_11()['Ix [A]'] == aprox(-i(r, 'L2'))


def test_13_12(spice, tmp_path):
    lineas = ['V1 p 0 dc 0 ac 1', 'L0 p a 2', 'L1 a 0 6', 'L2 g c 8', 'L3 c g 10', f'K12 L1 L2 {k(4, 6, 8)}']
    r = ac(spice, tmp_path, 'p1312', lineas)
    assert s.problema_13_12()['Leq [H]'] == aprox(zin(r, 'V1').imag)


def test_13_13(spice, tmp_path):
    lineas = [
        'Vt a 0 dc 0 ac 1',
        'R1 a b 4',
        'L1 0 b 5',
        'L2 c 0 5',
        f'K12 L1 L2 {k(2, 5, 5)}',
        'R2 c d 4',
        'C1 d e 1',
        'L3 e 0 2',
    ]
    r = ac(spice, tmp_path, 'p1313', lineas)
    assert s.problema_13_13()['Z [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_14(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', 10j),
        'R5 s p 5',
        'L1 p a 6',
        'L2 q a 8',
        f'K12 L1 L2 {k(2, 6, 8)}',
        f'C1 q r {1 / 3!r}',
        'R2 r 0 2',
        'Is 0 r dc 0 ac 4',
    ]
    vth, zth = thevenin_spice(spice, tmp_path, 'p1314', lineas, 'a')
    r = s.problema_13_14()
    assert r['VTh [V]'] == aprox(vth) and r['ZTh [Ω]'] == aprox(zth)


def test_13_15(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', ang(60, 30)),
        'R20 s m 20',
        'L1 0 m1 10',
        'Rx m1 m 1e-9',
        'L2 a m 20',
        f'K12 L1 L2 {k(5, 10, 20)}',
    ]
    vth, zth = thevenin_spice(spice, tmp_path, 'p1315', lineas, 'a')
    r = s.problema_13_15()
    assert r['IN [A]'] == aprox(vth / zth, rel=1e-6) and r['ZN [Ω]'] == aprox(zth, rel=1e-6)


def test_13_16(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 80',
        'R8 s p 8',
        'C1 p q 0.5',
        'L1 q 0 4',
        'L2 a a1 6',
        'Rx a1 b 1e-9',
        f'K12 L1 L2 {k(1, 4, 6)}',
        'R2 a b 2',
        'Rb b 0 1e6',
    ]
    vth, zth = thevenin_spice(spice, tmp_path, 'p1316', lineas, 'a', 'b')
    r = s.problema_13_16()
    assert r['IN [A]'] == aprox(vth / zth, rel=1e-6) and r['ZN [Ω]'] == aprox(zth, rel=1e-6)


def test_13_17(spice, tmp_path):
    lineas = [
        'Vt p 0 dc 0 ac 1',
        'R10 p m 10',
        'L1 m 0 12m',
        'L2 0 n 30m',
        'K12 L1 L2 0.6',
        'R60 n o 60',
        'L3 o 0 15m',
    ]
    r = ac(spice, tmp_path, 'p1317', lineas, 40 / 15e-3)
    assert s.problema_13_17()['Zent [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_18(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 120',
        'C1 s p 0.25',
        'L1 p m 5',
        'L2 q m 20',
        'K12 L1 L2 0.5',
        'Rm m m1 4',
        'Lm m1 0 6',
        'L3 q a 2',
    ]
    vth, zth = thevenin_spice(spice, tmp_path, 'p1318', lineas, 'a')
    r = s.problema_13_18()
    assert r['VTh [V]'] == aprox(vth) and r['ZTh [Ω]'] == aprox(zth)


def test_13_19(spice, tmp_path):
    bobinas = ['L1 0 a 40', 'L2 b 0 30', f'K12 L1 L2 {k(25, 40, 30)}']
    lineas = copia([*bobinas, 'I1 0 a dc 0 ac 1'], 'p') + copia([*bobinas, 'I2 0 b dc 0 ac 1'], 's')
    r = ac(spice, tmp_path, 'p1319', lineas)
    t = s.problema_13_19()
    za, zb, zc = t['Za [Ω]'], t['Zb [Ω]'], t['Zc [Ω]']
    assert za + zc == aprox(v(r, 'ap')) and zc == aprox(v(r, 'bp'))
    assert zb + zc == aprox(v(r, 'bs')) and zc == aprox(v(r, 'as'))


# --- Sección 13.3: energía en un circuito acoplado ---


def test_13_20(spice, tmp_path):
    lineas = [
        'Is 0 a dc 0 ac 3 90',
        'R4 a 0 4',
        'L1 a b 10m',
        'C1 b 0 200u',
        'L2 b c 10m',
        'K12 L1 L2 0.5',
        'R8 c d 8',
        'Vs d 0 dc 0 ac 20',
    ]
    omega = 1000.0
    r = ac(spice, tmp_path, 'p1320', lineas, omega)
    res = s.problema_13_20()
    i1, i2 = i(r, 'L1'), i(r, 'L2')
    assert res['I1 [A]'] == aprox(i1) and res['I2 [A]'] == aprox(i2)
    assert res['I3 [A]'] == aprox(v(r, 'b') / (-5j))
    matriz = [[10e-3, 5e-3], [5e-3, 10e-3]]
    assert semidefinida(matriz)
    t = 2e-3
    x1 = math.sqrt(2) * (i1 * cmath.exp(1j * omega * t)).real
    x2 = math.sqrt(2) * (i2 * cmath.exp(1j * omega * t)).real
    w = 0.5 * 10e-3 * x1**2 + 0.5 * 10e-3 * x2**2 + 5e-3 * x1 * x2
    assert res['w(2 ms) [J]'] == aprox(w) and w >= 0


def test_13_21(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', ang(36, 30)),
        'R5 s p 5',
        'L1 p m 6',
        'L2 q m 3',
        f'K12 L1 L2 {k(1, 6, 3)}',
        'R2 m 0 2',
        'C1 q r 0.25',
        'R4 r 0 4',
    ]
    r = ac(spice, tmp_path, 'p1321', lineas)
    res = s.problema_13_21()
    i2 = v(r, 'r') / 4
    assert res['I1 [A]'] == aprox(i(r, 'L1')) and res['I2 [A]'] == aprox(i2)
    assert res['P 4 Ω [W]'] == aprox(abs(i2) ** 2 * 4)


def red_13_22():
    """Netlist del circuito de los problemas 13.22 y 13.80 (ω = 1)."""
    return [
        'Vs s 0 dc 0 ac 50',
        'C1 s r 0.02',
        'L1 s m 40',
        'L2 r m 60',
        'L3 0 m1 80',
        'Rx m1 m 1e-9',
        f'K12 L1 L2 {k(20, 40, 60)}',
        f'K13 L1 L3 {k(10, 40, 80)}',
        f'K23 L2 L3 {k(30, 60, 80)}',
        'R100 r 0 100',
    ]


def test_13_22_y_13_80(spice, tmp_path):
    r = ac(spice, tmp_path, 'p1322', red_13_22())
    io = v(r, 's', 'r') / (-50j)
    assert s.problema_13_22()['Io [A]'] == aprox(io, rel=1e-6)
    assert s.problema_13_80()['Io [A]'] == aprox(io, rel=1e-6)
    assert semidefinida([[40, 20, 10], [20, 60, 30], [10, 30, 80]])


def test_13_23(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 12', 'L1 s m 0.5', 'C1 m 0 25m', 'L2 m n 1', f'K12 L1 L2 {k(0.2, 0.5, 1)}', 'R5 n 0 5']
    omega = 10.0
    r = ac(spice, tmp_path, 'p1323', lineas, omega)
    res = s.problema_13_23()
    i1, i2 = i(r, 'L1'), i(r, 'L2')
    assert fasor_de(res['i1(t) [A]'])[0] == pytest.approx(i1, rel=1e-3)
    assert fasor_de(res['i2(t) [A]'])[0] == pytest.approx(i2, rel=1e-3)
    t = 15e-3
    x1, x2 = (i1 * cmath.exp(1j * omega * t)).real, (i2 * cmath.exp(1j * omega * t)).real
    w = 0.25 * x1**2 + 0.5 * x2**2 + 0.2 * x1 * x2
    assert res['w(15 ms) [J]'] == aprox(w) and w >= 0
    assert semidefinida([[0.5, 0.2], [0.2, 1.0]])


def test_13_24(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 12',
        'R2 s p 2',
        'L1 p 0 4',
        'L2 0 q 2',
        f'K12 L1 L2 {k(1, 4, 2)}',
        'C1 q 0 0.25',
        'R1 q 0 1',
    ]
    omega = 4.0
    r = ac(spice, tmp_path, 'p1324', lineas, omega)
    res = s.problema_13_24()
    assert res['Vo [V]'] == aprox(v(r, 'q'))
    x1, x2 = (i(r, 'L1') * cmath.exp(8j)).real, (i(r, 'L2') * cmath.exp(8j)).real
    w = 2 * x1**2 + x2**2 + x1 * x2
    assert res['w(2 s) [J]'] == aprox(w) and w >= 0
    assert res['k'] == aprox(1 / math.sqrt(8)) and semidefinida([[4, 1], [1, 2]])


def test_13_25(spice, tmp_path):
    resto = [
        'C1 a x 0.5',
        'R2 x 0 2',
        'R1 a p 1',
        'L1 p 0 1',
        'L2 q 0 1',
        'K12 L1 L2 0.5',
        'R3 q r 3',
        'L3 r 0 2',
    ]
    fuente_y_4 = [fuente('Vs', 's', '0', ang(12, -90)), 'R4 s a 4']
    lineas = copia([*fuente_y_4, *resto], 'f') + copia(['Vt a 0 dc 0 ac 1', *resto], 'z')
    r = ac(spice, tmp_path, 'p1325', lineas, 2)
    res = s.problema_13_25()
    assert res['Zab [Ω]'] == aprox(zin(r, 'Vtz')) and res['Io [A]'] == aprox(-i(r, 'Vsf'))


def test_13_26(spice, tmp_path):
    base = ['Is 0 a dc 0 ac 4 60', 'R50 a 0 50', f'C1 a b {1 / 30!r}', 'L1 b 0 20', 'K12 L1 L2 0.601', 'R10 c 0 10']
    lineas = copia([*base, 'L2 c 0 40'], 'a') + copia([*base, 'L2 0 c 40'], 'b')
    r = ac(spice, tmp_path, 'p1326', lineas)
    res = s.problema_13_26()
    assert res['Io [A]'] == aprox(v(r, 'ca') / 10) and res['Io, punto abajo [A]'] == aprox(v(r, 'cb') / 10)


def test_13_27(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 40',
        'R8 s p 8',
        'L1 p 0 1',
        'L2 q 0 2',
        f'K12 L1 L2 {k(0.5, 1, 2)}',
        'R50 q 0 50',
        'R10 s q 10',
    ]
    r = ac(spice, tmp_path, 'p1327', lineas, 20)
    assert s.problema_13_27()['P 50 Ω [W]'] == aprox(0.5 * abs(v(r, 'q')) ** 2 / 50)


def test_13_28(spice, tmp_path):
    x = s.problema_13_28()['X [Ω]']

    def menos_p(reactancia):
        i1 = 1 / (8 + 12j - 1j * reactancia + 100 / (20 + 15j))
        return -(abs(10j * i1 / (20 + 15j)) ** 2) * 20

    optimo = minimize_scalar(menos_p, bounds=(0, 50), method='bounded', options={'xatol': 1e-10})
    assert x == pytest.approx(optimo.x, rel=1e-6)
    lineas = [
        'Vt i 0 dc 0 ac 1',
        'R8 i p 8',
        f'C1 p q {1 / x!r}',
        'L1 q 0 12',
        'L2 r 0 15',
        f'K12 L1 L2 {k(10, 12, 15)}',
    ]
    r = ac(spice, tmp_path, 'p1328', [*lineas, 'R20 r 0 20'])
    assert zin(r, 'Vt').imag == pytest.approx(0, abs=1e-9)


def test_13_29(spice, tmp_path):
    res = s.problema_13_29()
    lineas = []
    for n, kk in enumerate(res['k']):
        base = ['Vs s 0 dc 0 ac 165', 'R10 s p 10', 'L1 p 0 30m', 'L2 q 0 50m', f'K12 L1 L2 {kk!r}', 'R20 q 0 20']
        lineas += copia(base, f'k{n}')
    omega = 1000.0
    r = ac(spice, tmp_path, 'p1329', lineas, omega)
    for n, kk in enumerate(res['k']):
        i1, i2 = i(r, f'L1k{n}'), i(r, f'L2k{n}')
        assert 0.5 * abs(i1) ** 2 * 10 == aprox(320)
        m = kk * math.sqrt(30e-3 * 50e-3)
        x1, x2 = (i1 * cmath.exp(1.5e3j)).real, (i2 * cmath.exp(1.5e3j)).real
        w = 0.5 * 30e-3 * x1**2 + 0.5 * 50e-3 * x2**2 + m * x1 * x2
        assert res['w(1.5 s) [J]'][n] == aprox(w) and w >= 0
        assert kk <= 1 and semidefinida([[30e-3, m], [m, 50e-3]])


# --- Sección 13.4: transformadores lineales ---


def test_13_30(spice, tmp_path):
    lineas = [
        'Vt i 0 dc 0 ac 1',
        'L0 i p 40',
        'R25 p q 25',
        'L1 q 0 30',
        'L2 r 0 20',
        f'K12 L1 L2 {k(10, 30, 20)}',
        'R8 r t 8',
        f'C1 t 0 {1 / 6!r}',
    ]
    r = ac(spice, tmp_path, 'p1330', lineas)
    res = s.problema_13_30()
    assert res['Zent a) [Ω]'] == aprox(zin(r, 'Vt')) and res['Zent b) [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_31(spice, tmp_path):
    bobinas = ['L1 a 0 15', 'L2 b 0 20', f'K12 L1 L2 {k(5, 15, 20)}']
    lineas = copia([*bobinas, 'I1 0 a dc 0 ac 1'], 'p') + copia([*bobinas, 'I2 0 b dc 0 ac 1'], 's')
    r = ac(spice, tmp_path, 'p1331', lineas)
    z = np.array([[v(r, 'ap'), v(r, 'as')], [v(r, 'bp'), v(r, 'bs')]]) / 1j
    res = s.problema_13_31()
    la, lb, lc = res['T: La, Lb, Lc [H]']
    assert np.array([[la + lc, lc], [lc, lb + lc]]) == pytest.approx(z.real, rel=1e-6)
    pa, pb, pc = res['Π: LA, LB, LC [H]']
    gamma = np.array([[1 / pa + 1 / pc, -1 / pc], [-1 / pc, 1 / pb + 1 / pc]])  # Γ = L⁻¹ de la red Π
    assert np.linalg.inv(gamma) == pytest.approx(z.real, rel=1e-6)


def test_13_32(spice, tmp_path):
    la, lb, ma, mb, rr, omega = 2.0, 3.0, 1.0, 1.5, 5.0, 1.7
    lineas = [
        'Vt i 0 dc 0 ac 1',
        'Ri i i1 1e-9',
        'La1 i1 0 2',
        'La2 m 0 2',
        'Rm m m1 1e-9',
        'Lb1 m1 0 3',
        'Lb2 o 0 3',
        'R o 0 5',
        f'Ka La1 La2 {k(ma, la, la)}',
        f'Kb Lb1 Lb2 {k(mb, lb, lb)}',
    ]
    r = ac(spice, tmp_path, 'p1332', lineas, omega)
    numerador = omega**2 * rr * (la**2 + la * lb - ma**2) + 1j * omega**3 * (
        la**2 * lb + la * lb**2 - la * mb**2 - lb * ma**2
    )
    denominador = omega**2 * (la * lb + lb**2 - mb**2) - 1j * omega * rr * (la + lb)
    assert numerador / denominador == aprox(zin(r, 'Vt'), rel=1e-6)
    assert 'M_b^2' in s.problema_13_32()['Zent [Ω]']


def test_13_33(spice, tmp_path):
    lineas = [
        'Vt i 0 dc 0 ac 1',
        'R10 i p 10',
        'L1 p 0 12',
        'L2 0 q 40',
        f'K12 L1 L2 {k(15, 12, 40)}',
        'R20 q r 20',
        'C1 r 0 0.2',
    ]
    r = ac(spice, tmp_path, 'p1333', lineas)
    assert s.problema_13_33()['Zent [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_34(spice, tmp_path):
    lineas = [
        'Vt i 0 dc 0 ac 1',
        'R1 i p 1',
        'L1 p m 12',
        'L2 q m 10',
        f'K12 L1 L2 {k(6, 12, 10)}',
        'C1 m 0 0.5',
        'R8 q r 8',
        'L4 r 0 4',
    ]
    r = ac(spice, tmp_path, 'p1334', lineas)
    assert s.problema_13_34()['Z [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_35(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 16',
        'R10 s p 10',
        'L1 p 0 4',
        'L2 0 q 6',
        f'K12 L1 L2 {k(2, 4, 6)}',
        'R30 q r 30',
        'L3 r 0 20',
        'L4 u 0 15',
        f'K34 L3 L4 {k(12, 20, 15)}',
        'R5 u w 5',
        'C1 w 0 0.25',
    ]
    r = ac(spice, tmp_path, 'p1335', lineas)
    res = s.problema_13_35()
    assert res['I1 [A]'] == aprox(i(r, 'L1'))
    assert res['I2 [A]'] == aprox(v(r, 'q', 'r') / 30)
    assert res['I3 [A]'] == aprox(v(r, 'u', 'w') / 5)


# --- Sección 13.5: transformadores ideales ---


def test_13_36(spice, tmp_path):
    n = 2.0
    lineas = []
    for caso, datos in s.CASOS_13_36.items():
        primario = 'p 0' if datos['punto1'] == 'arriba' else '0 p'
        secundario = 't 0' if datos['punto2'] == 'arriba' else '0 t'
        lineas += copia(['V1 p 0 dc 0 ac 1', f'X1 {primario} {secundario} ideal n={n!r}', 'R3 t 0 3'], caso)
    r = ac(spice, tmp_path, 'p1336', lineas)
    textos = s.problema_13_36()
    for caso, datos in s.CASOS_13_36.items():
        i1 = -i(r, f'v1{caso}')
        sale = v(r, f't{caso}') / 3  # corriente que sale por el borne superior del secundario
        i2 = -sale if datos['i2_entra'] else sale
        tension, corriente = s.relaciones_13_36(caso)
        assert v(r, f't{caso}') / v(r, f'p{caso}') == aprox(tension * n)
        assert i2 / i1 == aprox(corriente / n)
        assert textos[f'{caso})'].startswith('V2 = nV1' if tension > 0 else 'V2 = −nV1')
        assert textos[f'{caso})'].endswith('I2 = I1/n' if corriente > 0 else 'I2 = −I1/n')


def test_13_37():
    r = s.problema_13_37()
    assert r['n'] == aprox(5) and 480 * r['I1 [A]'] == aprox(50e3) and 2400 * r['I2 [A]'] == aprox(50e3)
    assert r['I1 [A]'] == aprox(r['n'] * r['I2 [A]'])


def test_13_38_y_13_39(spice, tmp_path):
    r38 = s.problema_13_38()
    zl38 = r38['ZL [Ω]']
    assert abs(zl38) == aprox(230**2 / 4000) and math.cos(cmath.phase(zl38)) == aprox(0.6) and zl38.imag < 0
    zeq, z39, zhv = ang(2, 10), ang(0.8, 10), ang(60, -30)
    lineas = [
        'Vt i 0 dc 0 ac 1',
        f'Ra i a {zeq.real!r}',
        f'La a p {zeq.imag!r}',
        'X1 p 0 q 0 ideal n=0.1',
        f'Rl q q1 {zl38.real!r}',
        f'Cl q1 0 {-1 / zl38.imag!r}',
        'Vs s 0 dc 0 ac 1200',
        f'Rh s b {zhv.real!r}',
        f'Ch b c {-1 / zhv.imag!r}',
        'X2 c 0 d 0 ideal n=0.2',
        f'Rd d d1 {z39.real!r}',
        f'Ld d1 0 {z39.imag!r}',
    ]
    r = ac(spice, tmp_path, 'p1338', lineas)
    assert r38['Zent [Ω]'] == aprox(zin(r, 'Vt'))
    r39 = s.problema_13_39()
    assert r39['I1 [A]'] == aprox(-i(r, 'Vs')) and r39['I2 [A]'] == aprox(v(r, 'd') / z39)


def test_13_40(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 10', 'R1 s p 100', 'X1 p 0 q 0 ideal n=5', 'R2 q 0 200']
    r = ac(spice, tmp_path, 'p1340', lineas, 2000)
    assert s.problema_13_40()['P [W]'] == aprox(0.5 * abs(v(r, 'q')) ** 2 / 200)


def test_13_41(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 14', 'R10 s p 10', f'X1 p 0 0 q ideal n={1 / 3!r}', 'R2 q 0 2']
    r = ac(spice, tmp_path, 'p1341', lineas)
    res = s.problema_13_41()
    assert res['I1 [A]'] == aprox(v(r, 's', 'p') / 10) and res['I2 [A]'] == aprox(v(r, 'q') / 2)


def test_13_42(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 80', 'R50 s p 50', 'C1 p q 1', 'X1 q 0 r 0 ideal n=2', 'L1 r t 20', 'R2 t 0 2']
    r = ac(spice, tmp_path, 'p1342', lineas)
    assert s.problema_13_42()['P 2 Ω [W]'] == aprox(abs(v(r, 't')) ** 2 / 2)


def test_13_43(spice, tmp_path):
    lineas = ['Is 0 a dc 0 ac 2', 'R10 a 0 10', 'X1 a 0 b 0 ideal n=4', 'R12 b 0 12', 'Is2 0 b dc 0 ac 1']
    r = ac(spice, tmp_path, 'p1343', lineas)
    res = s.problema_13_43()
    assert res['V1 [V]'] == aprox(v(r, 'a')) and res['V2 [V]'] == aprox(v(r, 'b'))


def test_13_44_parte_de_ca(spice, tmp_path):
    vm, n, rr = 3.0, 2.0, 5.0
    lineas = [
        'Vo s 0 dc 5 ac 0',
        f'R1 s p {rr!r}',
        f'X1 p 0 0 b ideal n={n!r}',
        'Rm b b1 1e-9',
        f'Vm b1 0 dc 0 ac {vm!r}',
    ]
    r = ac(spice, tmp_path, 'p1344', lineas)
    assert v(r, 's', 'p') / rr == aprox(vm / (n * rr), rel=1e-6)
    assert -i(r, 'Vm') == aprox(vm / (n**2 * rr), rel=1e-6)
    res = s.problema_13_44()
    assert 'V_o/R' in res['i1(t) [A]'] and 'n^2R' in res['i2(t) [A]']


def test_13_45(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', -4j),
        'R48 s p 48',
        f'X1 p 0 0 q ideal n={1 / 3!r}',
        f'C1 q r {1 / 120!r}',
        'R8 r 0 8',
    ]
    r = ac(spice, tmp_path, 'p1345', lineas, 30)
    assert s.problema_13_45()['P 8 Ω [W]'] == aprox(0.5 * abs(v(r, 'r')) ** 2 / 8)


def test_13_46(spice, tmp_path):
    base = [
        fuente('Vs', 's', '0', ang(16, 60)),
        'L1 s p 16',
        'R10 p q 10',
        'R12 r t 12',
        'C1 t u 0.125',
        fuente('V2', 'u', '0', ang(10, 30)),
    ]
    lineas = copia([*base, 'X1 0 q r 0 ideal n=2'], 'a') + copia([*base, 'X1 q 0 r 0 ideal n=2'], 'b')
    r = ac(spice, tmp_path, 'p1346', lineas)
    res = s.problema_13_46()
    for caso in 'ab':
        assert res[f'{caso}) I1 [A]'] == aprox(i(r, f'L1{caso}'))
        assert res[f'{caso}) I2 [A]'] == aprox(i(r, f'V2{caso}'))


def test_13_47(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 4',
        'R1 s a 1',
        'R2 a p 2',
        'X1 p 0 b 0 ideal n=4',
        'R5 b 0 5',
        f'C1 a b {1 / 3!r}',
    ]
    r = ac(spice, tmp_path, 'p1347', lineas, 3)
    assert s.problema_13_47()['V [V]'] == aprox(v(r, 'b'))


def test_13_48(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 100', 'R8 s p 8', 'X1 p m q m ideal n=0.5', 'C1 m 0 0.25', 'R10 q r 10', 'L1 r 0 6']
    r = ac(spice, tmp_path, 'p1348', lineas)
    assert s.problema_13_48()['Ix [A]'] == aprox(v(r, 'm') / (-4j))


def test_13_49(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 12', 'R2 s p 2', 'X1 p 0 0 q ideal n=3', 'R6 q 0 6', 'C1 p q 0.05']
    r = ac(spice, tmp_path, 'p1349', lineas, 2)
    assert s.problema_13_49()['Ix [A]'] == aprox(v(r, 'p', 'q') * 2j * 0.05)


def test_13_50_y_13_51(spice, tmp_path):
    lineas = [
        'Vt a 0 dc 0 ac 1',
        'R8 a p 8',
        'L1 p q 12',
        'X1 q 0 r g1 ideal n=5',
        'R24 r s 24',
        'X2 g1 s u g2 ideal n=0.25',
        'R6 u w 6',
        'C1 w g2 0.1',
        'Rg1 g1 0 1e6',
        'Rg2 g2 0 1e6',
        'Vs s5 0 dc 0 ac 24',
        'R5 s5 p5 5',
        'C5 p5 q5 0.5',
        'X3 q5 0 r5 h1 ideal n=2',
        'R85 r5 t5 8',
        'X4 h1 t5 h2 u5 ideal n=3',
        'R36 u5 w5 36',
        'L5 w5 h2 18',
        'Rh1 h1 0 1e6',
        'Rh2 h2 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1350', lineas)
    assert s.problema_13_50()['Zent [Ω]'] == aprox(zin(r, 'Vt'))
    i1 = v(r, 's5', 'p5') / 5
    res = s.problema_13_51()
    assert res['I1 [A]'] == aprox(i1) and res['Zent [Ω]'] == aprox(24 / i1)


def potencia_reflejada(vth, rth, carga, n):
    """Potencia en una carga resistiva vista a través de un ideal 1:n desde una fuente (VTh, RTh), con VTh eficaz."""
    corriente = vth / (rth + carga / n**2)
    return abs(corriente) ** 2 * carga / n**2


def n_optimo(vth, rth, carga):
    """La n que maximiza la potencia en la carga, buscada numéricamente."""
    return minimize_scalar(
        lambda n: -potencia_reflejada(vth, rth, carga, n),
        bounds=(1e-3, 100),
        method='bounded',
        options={'xatol': 1e-10},
    ).x


def test_13_52_a_13_55_y_13_64(spice, tmp_path):
    r52, r53, r54, r64 = s.problema_13_52(), s.problema_13_53(), s.problema_13_54(), s.problema_13_64()
    assert r52['n'] == pytest.approx(n_optimo(120, 40, 10), rel=1e-6)
    assert r53['n'] == pytest.approx(n_optimo(20, 8, 200), rel=1e-6)
    assert r54['n'] == pytest.approx(n_optimo(10, 128, 8), rel=1e-6)
    assert r64['n'] == pytest.approx(n_optimo(12, 8e3, 30e3), rel=1e-6)
    assert r64['Pmáx [W]'] == aprox(potencia_reflejada(12, 8e3, 30e3, r64['n']))
    lineas = [
        'Vs s 0 dc 0 ac 120',
        'R40 s p 40',
        f'X1 p 0 q 0 ideal n={r52["n"]!r}',
        'R10 q 0 10',
        'Is 0 a dc 0 ac 4',
        'R5 a 0 5',
        'R3 a b 3',
        f'X2 b 0 c 0 ideal n={r53["n"]!r}',
        'R200 c 0 200',
        'Is2 0 a2 dc 0 ac 4',
        'R52 a2 0 5',
        'R32 a2 b2 3',
        'X3 b2 0 c2 0 ideal n=10',
        'R2002 c2 0 200',
        'Vth d 0 dc 0 ac 10',
        'R128 d e 128',
        f'X4 e 0 f 0 ideal n={r54["n"]!r}',
        'R8 f 0 8',
        'Vt g 0 dc 0 ac 1',
        'X5 g 0 h 0 ideal n=4',
        'R20 h j 20',
        'X6 j 0 l 0 ideal n=3',
        'R60 l 0 60',
    ]
    r = ac(spice, tmp_path, 'p1352', lineas)
    assert r52['Pmáx [W]'] == aprox(abs(v(r, 'q')) ** 2 / 10)
    assert r53['Pmáx [W]'] == aprox(abs(v(r, 'c')) ** 2 / 200)
    assert r53['P con n = 10 [W]'] == aprox(abs(v(r, 'c2')) ** 2 / 200)
    assert r54['I1 [A]'] == aprox(abs(v(r, 'd', 'e')) / 128) and r54['I2 [A]'] == aprox(abs(v(r, 'f')) / 8)
    assert r54['V1 [V]'] == aprox(abs(v(r, 'e'))) and r54['V2 [V]'] == aprox(abs(v(r, 'f')))
    assert s.problema_13_55()['Req [Ω]'] == aprox(zin(r, 'Vt'))


def test_13_56(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 46', 'R2 s p 2', 'X1 p m q m ideal n=2', 'R5 m 0 5', 'R10 q 0 10']
    r = ac(spice, tmp_path, 'p1356', lineas)
    assert s.problema_13_56()['P 10 Ω [W]'] == aprox(abs(v(r, 'q')) ** 2 / 10)


def test_13_57(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', 60j),
        'R2 s a 2',
        'X1 a 0 b 0 ideal n=2',
        f'C1 b c {1 / 6!r}',
        'R12 c 0 12',
        'Rx b b1 1e-9',
        'L1 b1 0 3',
    ]
    r = ac(spice, tmp_path, 'p1357', lineas)
    res = s.problema_13_57()
    i1 = v(r, 's', 'a') / 2
    i2 = v(r, 'b') / (12 - 6j) + i(r, 'L1')
    assert res['I1 [A]'] == aprox(i1) and res['I2 [A]'] == aprox(i2, rel=1e-6)
    assert res['V1 [V]'] == aprox(v(r, 'a')) and res['V2 [V]'] == aprox(v(r, 'b')) == res['Vo [V]']
    assert res['S fuente [VA]'] == aprox(60j * np.conj(-i(r, 'Vs')))


def test_13_58(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 80', 'R20a s p 20', 'X1 p 0 0 q ideal n=5', 'R100 q 0 100', 'R20b s q 20']
    r = ac(spice, tmp_path, 'p1358', lineas, 4)
    res = s.problema_13_58()
    assert res['P 20 Ω (primario) [W]'] == aprox(0.5 * abs(v(r, 's', 'p')) ** 2 / 20)
    assert res['P 20 Ω (de arriba) [W]'] == aprox(0.5 * abs(v(r, 's', 'q')) ** 2 / 20)
    assert res['P 100 Ω [W]'] == aprox(0.5 * abs(v(r, 'q')) ** 2 / 100)
    entregada = 0.5 * (80 * np.conj(-i(r, 'Vs'))).real
    assert sum(x for c, x in res.items() if c.startswith('P')) == aprox(entregada)


def test_13_59(spice, tmp_path):
    lineas = ['Vs s 0 dc 0 ac 40', 'R10 s p 10', 'X1 p m q m ideal n=4', 'R12 m 0 12', 'R20 q 0 20']
    r = ac(spice, tmp_path, 'p1359', lineas, 1000)
    res = s.problema_13_59()
    assert res['P 10 Ω [W]'] == aprox(0.5 * abs(v(r, 's', 'p')) ** 2 / 10)
    assert res['P 12 Ω [W]'] == aprox(0.5 * abs(v(r, 'm')) ** 2 / 12)
    assert res['P 20 Ω [W]'] == aprox(0.5 * abs(v(r, 'q')) ** 2 / 20)


def test_13_60(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 120',
        'R4 s p 4',
        'X1 p 0 q 0 ideal n=4',
        'R10 q 0 10',
        'R5 q r 5',
        'X2 r 0 u 0 ideal n=2',
        'R40 u 0 40',
    ]
    r = ac(spice, tmp_path, 'p1360', lineas)
    res = s.problema_13_60()
    assert res['I1 [A]'] == aprox(v(r, 's', 'p') / 4)
    assert res['I2 [A]'] == aprox(v(r, 'q') / 10 + v(r, 'q', 'r') / 5)
    assert res['I3 [A]'] == aprox(v(r, 'u') / 40) and res['P 40 Ω [W]'] == aprox(abs(v(r, 'u')) ** 2 / 40)


def test_13_61(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 24',
        'R2 s p 2',
        'X1 p 0 g1 q ideal n=5',
        'R14 q r 14',
        'R60 r g1 60',
        f'X2 g1 r u g2 ideal n={4 / 3!r}',
        'R160 u g2 160',
        'Rg1 g1 0 1e6',
        'Rg2 g2 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1361', lineas)
    res = s.problema_13_61()
    assert res['I1 [A]'] == aprox(v(r, 's', 'p') / 2) and res['I2 [A]'] == aprox(v(r, 'u', 'g2') / 160)
    assert res['Vo [V]'] == aprox(v(r, 'q', 'g1'))


def test_13_62(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 40',
        'L1 s p 4',
        'R6 p q 6',
        'X1 q 0 g1 r ideal n=2.5',
        'R8 r t 8',
        'C1 t w 0.05',
        'X2 g1 w u g2 ideal n=3',
        'R18 u x 18',
        'L2 x g2 45',
        'Rg1 g1 0 1e6',
        'Rg2 g2 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1362', lineas)
    res = s.problema_13_62()
    assert res['S fuente [VA]'] == aprox(40 * np.conj(-i(r, 'Vs')))
    assert res['P 18 Ω [W]'] == aprox(abs(v(r, 'u', 'x')) ** 2 / 18)


def test_13_63(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 12',
        'R1 s p 1',
        'X1 p 0 q g1 ideal n=2',
        f'C1 q r {1 / 6!r}',
        'R7 r t 7',
        'X2 t g1 g2 u ideal n=3',
        'R9 u w 9',
        'L1 w g2 18',
        'Rg1 g1 0 1e6',
        'Rg2 g2 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1363', lineas)
    res = s.problema_13_63()
    assert res['I1 [A]'] == aprox(v(r, 's', 'p'))
    assert res['I2 [A]'] == aprox(v(r, 'q', 'r') / (-6j)) and res['I3 [A]'] == aprox(v(r, 'u', 'w') / 9)


def test_13_65(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 200',
        'R10 s a 10',
        'X1 a 0 0 b ideal n=2',
        'R50 b c 50',
        'X2 c 0 d 0 ideal n=3',
        'R20 d 0 20',
        'R40 a d 40',
    ]
    r = ac(spice, tmp_path, 'p1365', lineas)
    assert s.problema_13_65()['P 20 Ω [W]'] == aprox(abs(v(r, 'd')) ** 2 / 20)


# --- Sección 13.6: autotransformadores ideales (un ideal entre la parte común y la parte serie) ---


def test_13_66_y_13_67(spice, tmp_path):
    lineas = [
        'Vs t 0 dc 0 ac 420',
        'X1 t 0 o t ideal n=3',
        'R1 o 0 120',
        'Vb o2 0 dc 0 ac 400',
        'X2 t2 0 o2 t2 ideal n=1.5',
        f'R2 t2 0 {160**2 / 5000!r}',
    ]
    r = ac(spice, tmp_path, 'p1366', lineas)
    r66, r67 = s.problema_13_66(), s.problema_13_67()
    assert r66['V2 [V]'] == aprox(abs(v(r, 'o'))) and r66['I1 [A]'] == aprox(abs(i(r, 'Vs')))
    assert r66['I2 [A]'] == aprox(abs(v(r, 'o')) / 120)
    assert r67['V2 [V]'] == aprox(abs(v(r, 't2'))) and r67['I1 [A]'] == aprox(abs(i(r, 'Vb')))
    assert r67['I2 [A]'] == aprox(abs(v(r, 't2')) * 5000 / 160**2)


def test_13_68_y_13_70(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', ang(20, 30)),
        'Rs s a 2',
        f'Cs a t {1 / 6!r}',
        'X1 t 0 o t ideal n=2.5',
        'RL o b 10',
        'LL b 0 40',
        'Vb s2 0 dc 0 ac 120',
        'Rb s2 a2 30',
        'Lb a2 o2 12',
        'X2 t2 0 o2 t2 ideal n=5',
        'RL2 t2 b2 20',
        'CL2 b2 0 0.025',
    ]
    r = ac(spice, tmp_path, 'p1368', lineas)
    res = s.problema_13_68()
    i1, i2 = -i(r, 'Vs'), v(r, 'o') / (10 + 40j)
    assert res['I1 [A]'] == aprox(i1) and res['I2 [A]'] == aprox(i2) and res['Io [A]'] == aprox(i2 - i1)
    assert res['P carga [W]'] == aprox(abs(i2) ** 2 * 10)
    assert res['P carga [W]'] == aprox((ang(20, 30) * np.conj(i1)).real - abs(i1) ** 2 * 2)
    assert s.problema_13_70()['P carga [W]'] == aprox(abs(v(r, 't2') / (20 - 40j)) ** 2 * 20)


def test_13_69(spice, tmp_path):
    res = s.problema_13_69()

    def menos_p(x):
        carga = x[0] + 1j * x[1]
        return -(abs(120 / (75 + 125j + carga / 4)) ** 2) * carga.real / 4

    optimo = minimize(menos_p, [100.0, 0.0], method='Nelder-Mead', options={'xatol': 1e-9, 'fatol': 1e-12})
    assert res['ZL [Ω]'] == pytest.approx(optimo.x[0] + 1j * optimo.x[1], rel=1e-5)
    zl = res['ZL [Ω]']
    lineas = [
        'Vs s 0 dc 0 ac 120',
        'R75 s a 75',
        'L1 a t 125',
        'X1 t 0 o t ideal n=1',
        f'RL o b {zl.real!r}',
        f'CL b 0 {-1 / zl.imag!r}',
    ]
    r = ac(spice, tmp_path, 'p1369', lineas)
    assert res['Pmáx [W]'] == aprox(abs(v(r, 'o') / zl) ** 2 * zl.real)


def test_13_71(spice, tmp_path):
    n1, n2, carga = 3.0, 2.0, 4 + 3j
    lineas = ['Vt o 0 dc 0 ac 1', f'X1 t 0 o t ideal n={n1 / n2!r}', 'RL t b 4', 'LL b 0 3']
    r = ac(spice, tmp_path, 'p1371', lineas)
    assert zin(r, 'Vt') == aprox((1 + n1 / n2) ** 2 * carga)
    assert s.problema_13_71()['Zent'] == '$(1 + N_1/N_2)^2 Z_L$'


# --- Sección 13.7: transformadores trifásicos ---


def test_13_72():
    r = s.problema_13_72()
    assert RAIZ3 * 12470 * r['I línea entrada [A]'] == aprox(60e6, rel=1e-4)
    assert RAIZ3 * r['V línea salida [V]'] * r['I línea salida [A]'] == aprox(60e6, rel=1e-4)
    assert r['n'] == aprox(7200 / 12470) and r['I devanado primario [A]'] * 12470 == aprox(20e6)


def test_13_73(spice, tmp_path):
    lineas = [
        'V1 l1 0 dc 0 ac 450',
        fuente('V2', 'l2', '0', ang(450, -120)),
        fuente('V3', 'l3', '0', ang(450, 120)),
        f'Xa l1 l2 a n ideal n={1 / 3!r}',
        f'Xb l2 l3 b n ideal n={1 / 3!r}',
        f'Xc l3 l1 c n ideal n={1 / 3!r}',
    ]
    for fase in 'abc':
        lineas += [f'R{fase} {fase} {fase}1 8', f'C{fase} {fase}1 0 {1 / 6!r}']
    r = ac(spice, tmp_path, 'p1373', lineas)
    res = s.problema_13_73()
    ia, ic = v(r, 'a') / (8 - 6j), v(r, 'c') / (8 - 6j)
    assert res['I2 [A]'] == aprox(-i(r, 'V2')) and res['Ic [A]'] == aprox(ic)
    assert abs(ia) == aprox(450 * RAIZ3 / 3 / 10)  # fase del secundario = línea del primario / 3
    assert abs(res['I2 [A]']) == aprox(RAIZ3 * abs(ia) / 3)  # línea del Δ = √3 · corriente del devanado
    assert res['P carga [W]'] == aprox(sum(abs(v(r, f) / (8 - 6j)) ** 2 * 8 for f in 'abc'))


def test_13_74_y_13_75():
    r = s.problema_13_74()
    s_total = 120e3 / 0.8
    assert RAIZ3 * 600 * r['ILS [A]'] == aprox(s_total) and RAIZ3 * 2400 * r['ILP [A]'] == aprox(s_total)
    assert r['IPS [A]'] * 600 * 3 == aprox(s_total) and r['IPP [A]'] * 2400 * 3 == aprox(s_total)
    assert r['S por fase [kVA]'] == aprox(50)
    r75 = s.problema_13_75()
    assert r75['n'] * 4500 * RAIZ3 == aprox(900)
    assert RAIZ3 * 4500 * r75['ILp [A]'] == aprox(120e3) and RAIZ3 * 900 * r75['ILs [A]'] == aprox(120e3)


def test_13_76_con_tensiones_de_linea():
    r = s.problema_13_76()
    van = 240 / RAIZ3
    ia = ang(r['IL carga [A]'], math.degrees(math.acos(0.85)))
    ib = ia * ang(1, -120)
    vab_sec = van * RAIZ3 * ang(1, 30) + (0.05 + 0.1j) * (ia - ib)
    assert r['VL secundario [V]'] == aprox(abs(vab_sec))
    assert r['IL primario [A]'] == aprox(abs(vab_sec) * r['IL carga [A]'] / 2640)
    assert RAIZ3 * 240 * r['IL carga [A]'] == aprox(60e3)


def test_13_77():
    r = s.problema_13_77()
    assert r['n'] * 13.2e3 / RAIZ3 == aprox(120) and r['I línea [A]'] * 13.2e3 / RAIZ3 == aprox(100)
    otra = 'con 13.2 kV en el primario: '
    assert r[otra + 'n'] * 13.2e3 == aprox(120) and r[otra + 'I línea [A]'] * 13.2e3 == aprox(100)


# --- Sección 13.8: análisis con ngspice ---


def test_13_78(spice, tmp_path):
    lineas = [
        fuente('Vs', 's', '0', ang(100, -30)),
        'R20 s p 20',
        'L1 p m 80',
        'L2 q m 60',
        'K12 L1 L2 0.5',
        'R40 m 0 40',
        'R50 q 0 50',
    ]
    r = ac(spice, tmp_path, 'p1378', lineas)
    res = s.problema_13_78()
    assert res['I1 [A]'] == aprox(i(r, 'L1')) and res['I2 [A]'] == aprox(v(r, 'q') / 50)


def test_13_79(spice, tmp_path):
    lineas = [
        'V1 a 0 dc 0 ac 60',
        'L1 a x 100',
        'R80 x b 80',
        'L2 a c 50',
        'L3 c c1 80',
        'Rx c1 0 1e-9',
        f'K12 L1 L2 {k(15, 100, 50)}',
        f'K13 L1 L3 {k(10, 100, 80)}',
        'R40 c y 40',
        'C1 y b 0.05',
        fuente('V2', 'b', '0', 20j),
    ]
    r = ac(spice, tmp_path, 'p1379', lineas)
    res = s.problema_13_79()
    assert res['I1 [A]'] == aprox(-i(r, 'V1'), rel=1e-6) and res['I2 [A]'] == aprox(i(r, 'L1'), rel=1e-6)
    assert res['I3 [A]'] == aprox(-i(r, 'V2'), rel=1e-6)


def test_13_81(spice, tmp_path):
    omega = 2 * math.pi * 100
    lineas = [
        'Vs s 0 dc 0 ac 120',
        'R70 s p 70',
        'C1 p q 50u',
        'L8 q 0 8',
        'L4 m r 4',
        'L2 m g 2',
        f'K84 L8 L4 {k(2, 8, 4)}',
        f'K82 L8 L2 {k(1, 8, 2)}',
        'R100 r t 100',
        'L3 t u 3',
        'R200 m u 200',
        'C2 u g 60u',
        'Rg g 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1381', lineas, omega)
    res = s.problema_13_81()
    assert res['I1 [A]'] == aprox(v(r, 's', 'p') / 70) and res['I2 [A]'] == aprox(v(r, 'r', 't') / 100)
    assert res['I3 [A]'] == aprox(v(r, 'u', 'g') * 1j * omega * 60e-6)


def test_13_82(spice, tmp_path):
    lineas = [
        fuente('V1', 's', '0', ang(40, 60)),
        'R2 s p 2',
        'C1 p q 0.25',
        'X1 q 0 r 0 ideal n=2',
        f'C2 r w {1 / 12!r}',
        'R16 s x 16',
        'L1 x w 8',
        'R20 w y 20',
        'V2 y 0 dc 0 ac 30',
    ]
    r = ac(spice, tmp_path, 'p1382', lineas)
    res = s.problema_13_82()
    assert res['V1 [V]'] == aprox(v(r, 'q')) and res['V2 [V]'] == aprox(v(r, 'r'))
    assert res['Io [A]'] == aprox(-i(r, 'L1'))


def test_13_83(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 6',
        'R1 s p 1',
        'X1 p 0 a 0 ideal n=2',
        'C1 a b 0.1',
        'R8 b 0 8',
        'R6 b c 6',
        'E1 c d b 0 2',
        'X2 0 d h e ideal n=0.5',
        'R4 e f 4',
        'L1 f h 2',
        'Rh h 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1383', lineas)
    res = s.problema_13_83()
    assert res['Ix [A]'] == aprox(v(r, 'a', 'b') / (-10j)) and res['Vx [V]'] == aprox(v(r, 'b'))
    assert res['Vo [V]'] == aprox(v(r, 'e', 'h'))


def test_13_84(spice, tmp_path):
    lineas = [
        'Vs s 0 dc 0 ac 440',
        'R50 s p 50',
        'L1 p q 80',
        'X1 q m g1 r ideal n=2',
        'R40 r t 40',
        f'C1 t g1 {1 / 30!r}',
        'X2 0 m u g2 ideal n=3',
        'R60 u w 60',
        'L2 w g2 50',
        'Rg1 g1 0 1e6',
        'Rg2 g2 0 1e6',
    ]
    r = ac(spice, tmp_path, 'p1384', lineas)
    res = s.problema_13_84()
    assert res['I1 [A]'] == aprox(i(r, 'L1')) and res['I2 [A]'] == aprox(v(r, 'r', 't') / 40)
    assert res['I3 [A]'] == aprox(v(r, 'u', 'w') / 60)


# --- Sección 13.9 y problemas de mayor extensión: datos de placa ---


def test_13_85_a_13_92():
    assert 8 * (3000 / s.problema_13_85()['N2 [vueltas]']) ** 2 == aprox(7200)
    assert s.problema_13_86()['Z reflejada [Ω]'] == aprox(3 * (2400 / 48) ** 2)
    assert 300 / s.problema_13_87()['n'] ** 2 == aprox(75)
    r88 = s.problema_13_88()
    assert r88['P [W]'] == aprox((12.6 / 0.1) * 2.5)  # potencia del primario = la del secundario
    r89 = s.problema_13_89()
    assert 240 * r89['I1 [A]'] == aprox(120 * r89['I2 [A]']) == aprox(10e3)
    r90 = s.problema_13_90()
    assert r90['N2 [vueltas]'] / r90['N1 [vueltas]'] == aprox(r90['n']) and 2400 * r90['I1 [A]'] == aprox(4e3)
    r91 = s.problema_13_91()
    assert r91['I2 [A]'] * 240 == aprox(r91['S [kVA]'] * 1e3) == aprox(25e3 * 75)
    r92 = s.problema_13_92()
    assert 4800 * r92['I1 [A]'] == aprox(r92['P [W]']) and r92['V2 [V]'] ** 2 / 10 == aprox(r92['P [W]'])


def test_13_93_sumas_con_puntos():
    # Tensiones de cada devanado, del borne con punto al otro: a-b, d-c, e-f, g-h.
    vab, vdc, vef, vgh = 110, 110, 32, 18
    # a) a con d y b con c (paralelo: los dos devanados tienen la misma tensión); f con h: salida e-g.
    assert vab == vdc and vef - vgh == 14
    # b) b con d: entrada a-c = vab + vdc; f con g: salida e-h = vef + vgh.
    assert vab + vdc == 220 and vef + vgh == 50
    r = s.problema_13_93()
    assert '(32 − 18)' in r['a)'] and '(32 + 18)' in r['b)']


def test_13_94_y_13_95():
    r = s.problema_13_94()
    assert r['V salida correcta [V]'] == 550 and r['V salida incorrecta [V]'] == 330
    r95 = s.problema_13_95()
    assert 7200 * r95['I1 [A]'] == aprox(10 * 120**2 / 144) and r95['n'] == aprox(1 / 60)
