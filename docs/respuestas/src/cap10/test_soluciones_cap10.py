"""Pruebas de las soluciones del capítulo 10: completitud, forma y una comprobación independiente de cada problema.

1. Forma: hay una función por problema, cada resultado trae 'metodo' y las funciones del tiempo de la página
   reproducen, con 4 cifras, las senoides calculadas en el módulo.
2. Circuitos: cada uno se vuelve a escribir como netlist de ngspice, con los valores de los elementos o, cuando la
   figura da impedancias, con ω = 1 rad/s (jX → L = X H, −jX → C = 1/X F). Un análisis .ac de un solo punto devuelve
   las tensiones de nodo complejas; las corrientes se miden con fuentes de 0 V en serie.
3. Superposición: un .ac por frecuencia (las demás fuentes con valor de ca nulo) y un .op para la continua; la suma en
   el tiempo debe coincidir con la del módulo.
4. Amplificadores operacionales: fuente E de ganancia 10⁷ entre las entradas.
5. Thevenin y Norton: la red original y su equivalente se cargan, en ngspice, con dos impedancias de prueba; las
   tensiones de carga deben coincidir.
6. Respuestas simbólicas: la fórmula se escribe aquí con NumPy y se compara con ngspice para valores de ejemplo.
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap10 as s
from scipy.optimize import brentq

GRADOS = math.pi / 180


def ang(modulo, angulo_grados):
    """Fasor en forma exponencial (repetido aquí para no depender del módulo)."""
    return modulo * np.exp(1j * angulo_grados * GRADOS)


def aprox(x, rel=1e-6, abs=1e-9):
    """Tolerancia de las simulaciones de ngspice y de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


def aprox_ao(x):
    """Tolerancia con amplificadores operacionales de ganancia finita (10⁷)."""
    return pytest.approx(x, rel=1e-5, abs=1e-9)


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_10_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 97))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_10_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor) and '*' not in clave
        if isinstance(valor, (float, complex)):
            assert cmath.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


NUMERO = r'-?[\d.]+(?:\\times 10\^\{-?\d+\})?'
TERMINO = re.compile(
    rf'(?P<a>{NUMERO})?\\cos\((?P<w>{NUMERO}|10\^\{{\d+\}})?t(?: (?P<s>[+-]) (?P<p>[\d.]+)\^\\circ)?\)'
)


def numero(texto):
    """Valor de un número escrito como «1.5» o «4\\times 10^{4}»; «10^{5}» es 1e5."""
    if texto.startswith('10^{'):
        return 10.0 ** int(texto[4:-1])
    if '\\times' in texto:
        mantisa, exponente = texto.split('\\times 10^{')
        return float(mantisa) * 10.0 ** int(exponente.rstrip('}'))
    return float(texto)


def evaluar_formula(texto, t):
    """Valor en t de una suma «C + A\\cos(Wt ± P^\\circ) + …» escrita en KaTeX."""
    cuerpo = texto.strip('$')
    terminos = list(TERMINO.finditer(cuerpo))
    assert terminos, texto
    resto = TERMINO.sub('', cuerpo).replace('+', ' ').split()
    total = sum(float(c) for c in resto) * np.ones_like(t)
    for m in terminos:
        amplitud = numero(m['a']) if m['a'] else 1.0
        omega = numero(m['w']) if m['w'] else 1.0
        fase = float(m['p'] or 0) * (-1 if m['s'] == '-' else 1)
        total = total + amplitud * np.cos(omega * t + fase * GRADOS)
    return total


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_formulas_coinciden_con_las_senoides(n):
    """Cada función del tiempo de la página reproduce, con 4 cifras, una función calculada en el módulo."""
    resultado = getattr(s, f'problema_10_{n}')()
    candidatas = list(s.senoides(n).values())
    for clave, valor in resultado.items():
        if not isinstance(valor, str) or '\\cos(' not in valor or '\\omega' in valor:
            continue
        x0 = candidatas[0]
        omegas = [x.omega for x in getattr(x0, 'terminos', [x0])]
        t = np.linspace(0, 4 * math.pi / min(omegas), 201)
        formula = evaluar_formula(valor, t)
        assert any(np.allclose(formula, x(t), rtol=0, atol=2e-3 * x.amplitud) for x in candidatas), (n, clave)


# --- Herramientas de ngspice ---


def ac(spice, tmp_path, nombre, lineas, omega):
    """Corre un .ac de un punto a la pulsación dada; devuelve las tensiones de nodo y corrientes de rama."""
    f = omega / (2 * math.pi)
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e12', *lineas, f'.ac lin 1 {f!r} {f!r}', '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def op(spice, tmp_path, nombre, lineas):
    """Corre un .op (continua)."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, '.options rshunt=1e12', *lineas, '.op', '.end', '']), encoding='utf-8')
    return spice(ruta)


def impedancia(nombre, a, b, z, omega=1.0):
    """Líneas de una impedancia z entre a y b a la pulsación omega: R en serie con L (X > 0) o C (X < 0)."""
    z = complex(z)
    if abs(z.imag) < 1e-12:
        return [f'R{nombre} {a} {b} {z.real!r}']
    lineas, nodo = [], a
    if abs(z.real) > 1e-12:
        nodo = f'{nombre}m'
        lineas.append(f'R{nombre} {a} {nodo} {z.real!r}')
    if z.imag > 0:
        lineas.append(f'L{nombre} {nodo} {b} {z.imag / omega!r}')
    else:
        lineas.append(f'C{nombre} {nodo} {b} {-1 / (z.imag * omega)!r}')
    return lineas


def fuente(nombre, a, b, valor):
    """Fuente independiente de ca (V o I según el nombre) con el fasor dado."""
    valor = complex(valor)
    return f'{nombre} {a} {b} dc 0 ac {abs(valor)!r} {math.degrees(cmath.phase(valor))!r}'


def ao(nombre, mas, menos, salida):
    """Amplificador operacional casi ideal: fuente E de ganancia 10⁷."""
    return f'E{nombre} {salida} 0 {mas} {menos} 1e7'


def i(v, nombre):
    """Corriente de una fuente de tensión de la netlist (de su + a su − por dentro de la fuente)."""
    return v[f'{nombre.lower()}#branch']


def zin(spice, tmp_path, nombre, lineas, nodo, omega=1.0):
    """Impedancia vista entre el nodo y tierra: se inyecta 1 A y se lee la tensión."""
    return ac(spice, tmp_path, nombre, [f'Iprueba 0 {nodo} dc 0 ac 1', *lineas], omega)[nodo]


def comprobar_equivalente(spice, tmp_path, nombre, lineas, a, b, vth, zth, omega=1.0):
    """Carga la red y su equivalente de Thevenin con dos impedancias de prueba y compara las tensiones de carga."""
    for k, carga in enumerate((5 + 3j, 2 - 7j)):
        v = ac(spice, tmp_path, f'{nombre}o{k}', [*lineas, *impedancia('carga', a, b, carga, omega)], omega)
        v_original = v[a.lower()] - (v[b.lower()] if b != '0' else 0)
        equivalente = [
            fuente('Veq', 'x', '0', vth),
            *impedancia('th', 'x', 't', zth, omega),
            *impedancia('carga', 't', '0', carga, omega),
        ]
        v_equivalente = ac(spice, tmp_path, f'{nombre}e{k}', equivalente, omega)['t']
        assert v_original == aprox(v_equivalente, rel=1e-5)


# --- Sección 10.2: análisis nodal ---


def test_10_1_a_10_5(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1001', ['V1 s 0 dc 0 ac 2', 'R1 s b 1', 'C1 b 0 1', 'L1 b 0 1', 'R2 b 0 1'], 10)
    assert -i(v, 'V1') == aprox(s.senoides(1)['i'].fasor)
    v = ac(spice, tmp_path, 'p1002', ['V1 s 0 dc 0 ac 4', 'R1 s o 2', 'C1 o 0 0.2', 'L1 o 0 4'], 1)
    assert v['o'] == aprox(s.problema_10_2()['Vo [V]'])
    lineas = [
        fuente('V1', 's', '0', ang(16, -90)),
        'R1 s b 4',
        f'C1 b n {1 / 12!r}',
        'R2 n 0 1',
        'I1 0 n dc 0 ac 2',
        'L1 n c 2',
        'R3 c 0 6',
    ]
    v = ac(spice, tmp_path, 'p1003', lineas, 4)
    assert v['n'] == aprox(s.senoides(3)['vo'].fasor)
    lineas = ['V1 s 0 dc 0 ac 50', 'Vm s m 0', 'R1 m n 2k', 'L1 n 0 0.5', 'C1 n b 2u', 'H1 b 0 Vm 30']
    v = ac(spice, tmp_path, 'p1004', lineas, 1e3)
    assert abs(i(v, 'Vm')) < 1e-9 and s.problema_10_4()['I1 [A]'] == 0
    assert v['n'] == aprox(50)
    lineas = ['V1 s 0 dc 0 ac 25', 'Vm s m 0', 'R1 m n 2k', 'L1 n 0 0.25', 'C1 n b 2u', 'H1 b 0 Vm 10']
    v = ac(spice, tmp_path, 'p1005', lineas, 4e3)
    assert i(v, 'Vm') * 1e3 == aprox(s.senoides(5)['io'].fasor)


def test_10_6_a_10_10(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1006', ['E1 p 0 c 0 4', 'R1 p b 20', 'I1 0 b dc 0 ac 3', 'L1 b c 10', 'R2 c 0 20'], 1)
    assert v['c'] == aprox(s.problema_10_6()['Vx [V]'])
    lineas = [
        fuente('V1', 's', '0', ang(120, -15)),
        'R1 s m 40',
        'L1 m v 20',
        fuente('I1', 'v', '0', ang(6, 30)),
        f'C1 v 0 {1 / 30!r}',
        'R2 v 0 50',
    ]
    v = ac(spice, tmp_path, 'p1007', lineas, 1)
    assert v['v'] == aprox(s.problema_10_7()['V [V]'])
    assert v['v'] == aprox(s.problema_10_54()['V [V]'])
    lineas = [
        fuente('I1', '0', 'a', ang(6, 15)),
        'R1 a 0 20',
        'C1 a 0 50u',
        'R2 a b 40',
        'L1 b 0 0.1',
        'G1 b a a 0 0.1',
    ]
    v = ac(spice, tmp_path, 'p1008', lineas, 200)
    assert (v['a'] - v['b']) / 40 == aprox(s.senoides(8)['io'].fasor)
    lineas = [
        'V1 s 0 dc 0 ac 10',
        'R1 s a 20',
        'Vm a m 0',
        'R2 m 0 20',
        'C1 a b 50u',
        'F1 b 0 Vm 4',
        'L1 b c 10m',
        'R3 c 0 30',
    ]
    v = ac(spice, tmp_path, 'p1009', lineas, 1e3)
    assert v['c'] == aprox(s.senoides(9)['vo'].fasor)
    lineas = [
        fuente('I1', '0', 'a', ang(36, -90)),
        'R1 a 0 2k',
        'L1 a 0 50m',
        'C1 a b 2u',
        'G1 b 0 a 0 0.1',
        'R2 b 0 4k',
    ]
    v = ac(spice, tmp_path, 'p1010', lineas, 2e3)
    assert v['b'] == aprox(s.senoides(10)['vo'].fasor)


def test_10_11_a_10_15(spice, tmp_path):
    lineas = ['V1 a 0 dc 0 ac 4', 'C1 a x 0.2', 'Vm x c 0', 'R1 a b 2', 'R2 b c 2', 'F1 0 b Vm 2', 'L1 c 0 8']
    v = ac(spice, tmp_path, 'p1011', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_11()['Io [A]'])
    lineas = [
        fuente('I1', '0', 'a', ang(20, -90)),
        'R1 a 0 20',
        'R2 a b 10',
        'F1 a b Vm 2',
        'C1 b 0 50u',
        'L1 b m 10m',
        'Vm m 0 0',
    ]
    v = ac(spice, tmp_path, 'p1012', lineas, 1e3)
    assert i(v, 'Vm') == aprox(s.senoides(12)['io'].fasor)
    lineas = [
        fuente('V1', 's', '0', ang(40, 30)),
        'C1 s b 0.5',
        'R1 b 0 3',
        'R2 b m 8',
        'L1 m c 6',
        'R3 c 0 10',
        'I1 0 c dc 0 ac 5',
    ]
    v = ac(spice, tmp_path, 'p1013', lineas, 1)
    assert v['b'] == aprox(s.problema_10_13()['Vx [V]'])
    lineas = ['L1 1 2 4', fuente('I1', '1', '2', ang(20, 30)), 'C1 1 0 0.5', 'R1 1 0 10', 'L2 2 0 2', 'C2 2 0 0.2']
    v = ac(spice, tmp_path, 'p1014', lineas, 1)
    r = s.problema_10_14()
    assert (v['1'], v['2']) == (aprox(r['V1 [V]']), aprox(r['V2 [V]']))
    v = ac(spice, tmp_path, 'p1015', LINEAS_10_15, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_15()['I [A]'])
    assert i(v, 'Vm') == aprox(s.problema_10_33()['I [A]'])


LINEAS_10_15 = [
    fuente('V1', 's', '0', ang(20, -90)),
    'R1 s a 2',
    'C1 a m 0.5',
    'Vm m 0 0',
    'L1 a b 1',
    'I1 a b dc 0 ac 5',
    'F1 0 b Vm 2',
    'R2 b 0 4',
]
LINEAS_10_19 = ['V1 l m dc 0 ac 12', 'L1 l r 2', 'R1 m r 4', 'R2 l 0 2', 'C1 m 0 0.25', 'G1 0 r l 0 0.2']


def test_10_16_a_10_19(spice, tmp_path):
    lineas = ['I1 0 a dc 0 ac 2', 'R1 a 0 5', 'L1 a b 4', f'C1 b 0 {1 / 3!r}', fuente('I2', '0', 'b', ang(3, 45))]
    v = ac(spice, tmp_path, 'p1016', lineas, 1)
    assert v['a'] - v['b'] == aprox(s.problema_10_16()['Vx [V]'])
    lineas = [fuente('V1', 'a', '0', ang(100, 20)), 'L1 a b 4', 'R1 b 0 3', 'R2 a c 1', 'C1 c 0 0.5', 'R3 b c 2']
    v = ac(spice, tmp_path, 'p1017', lineas, 1)
    assert (v['b'] - v['c']) / 2 == aprox(s.problema_10_17()['Io [A]'])
    lineas = [
        fuente('I1', '0', 'a', ang(4, 45)),
        'R1 a 0 2',
        'R2 a m 8',
        'L1 m b 6',
        'G1 0 b a 0 2',
        'C1 b 0 1',
        'R3 b n 4',
        'L2 n c 5',
        'C2 c 0 0.5',
    ]
    v = ac(spice, tmp_path, 'p1018', lineas, 1)
    assert v['c'] == aprox(s.problema_10_18()['Vo [V]'])
    v = ac(spice, tmp_path, 'p1019', LINEAS_10_19, 1)
    assert v['l'] == aprox(s.problema_10_19()['Vo [V]'])
    assert v['l'] == aprox(s.problema_10_82()['Vo [V]'])


def test_10_20_amplitud_y_fase(spice, tmp_path):
    r, ind, c = 100.0, 0.1, 10e-6
    for omega in (500.0, 2000.0):
        lineas = ['V1 s 0 dc 0 ac 1 -90', f'R1 s o {r!r}', f'L1 o 0 {ind!r}', f'C1 o 0 {c!r}']
        vo = ac(spice, tmp_path, f'p1020w{int(omega)}', lineas, omega)['o']
        amplitud = omega * ind / math.sqrt(r**2 * (1 - omega**2 * ind * c) ** 2 + omega**2 * ind**2)
        fase = 90 - math.degrees(math.atan2(omega * ind, r * (1 - omega**2 * ind * c)))
        assert abs(vo) == aprox(amplitud)
        assert math.degrees(cmath.phase(vo)) + 90 == aprox(fase)
        assert s.h_10_20(r, ind, c, omega) == aprox(vo * 1j)
        if omega == 500.0:  # debajo de la resonancia vale la arcotangente común de la página
            assert fase == aprox(90 - math.degrees(math.atan(omega * ind / (r * (1 - omega**2 * ind * c)))))


def test_10_21_casos_limite(spice, tmp_path):
    r, ind, c = 50.0, 0.2, 5e-6
    w0 = 1 / math.sqrt(ind * c)
    redes = {
        'a': [f'R1 s x {r!r}', f'L1 x o {ind!r}', f'C1 o 0 {c!r}'],
        'b': [f'R1 s x {r!r}', f'C1 x o {c!r}', f'L1 o 0 {ind!r}'],
    }
    esperado = {'a': (1, 0, -1j * math.sqrt(ind / c) / r), 'b': (0, 1, 1j * math.sqrt(ind / c) / r)}
    for caso, lineas in redes.items():
        for k, omega in enumerate((w0 * 1e-4, w0 * 1e4, w0)):
            vo = ac(spice, tmp_path, f'p1021{caso}{k}', ['V1 s 0 dc 0 ac 1', *lineas], omega)['o']
            assert vo == pytest.approx(esperado[caso][k], abs=2e-3)
            assert s.h_10_21(caso, r, ind, c, omega) == aprox(vo)
        h = (
            1 / (1 - w0**2 * ind * c + 1j * w0 * r * c)
            if caso == 'a'
            else -(w0**2) * ind * c / (1 - w0**2 * ind * c + 1j * w0 * r * c)
        )
        assert h == aprox(esperado[caso][2])


def test_10_22_y_10_23_formulas(spice, tmp_path):
    r1, r2, ind, c, omega = 10.0, 5.0, 0.01, 1e-3, 300.0
    lineas = ['V1 s 0 dc 0 ac 1', f'R1 s o {r1!r}', f'R2 o m {r2!r}', f'L1 m 0 {ind!r}', f'C1 o 0 {c!r}']
    vo = ac(spice, tmp_path, 'p1022', lineas, omega)['o']
    formula = (r2 + 1j * omega * ind) / (r1 + r2 - omega**2 * ind * c * r1 + 1j * omega * (ind + r1 * r2 * c))
    assert vo == aprox(formula) == aprox(s.h_10_22(r1, r2, ind, c, omega))
    r, ind, c, omega = 20.0, 0.05, 100e-6, 300.0
    lineas = ['V1 s 0 dc 0 ac 1', f'R1 s o {r!r}', f'L1 o m {ind!r}', f'C1 m 0 {c!r}', f'C2 o 0 {c!r}']
    v = ac(spice, tmp_path, 'p1023', lineas, omega)['o']
    x = omega**2 * ind * c
    formula = (1 - x) / (1 - x + 1j * omega * r * c * (2 - x))
    assert v == aprox(formula) == aprox(s.h_10_23(r, ind, c, omega))


# --- Sección 10.3: análisis de lazos ---


def test_10_24_a_10_28(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1024', ['V1 s 0 dc 0 ac 4', 'R1 s o 2', 'C1 o 0 0.2', 'L1 o 0 4'], 1)
    r = s.problema_10_24()
    assert v['o'] == aprox(r['Vo [V]'])
    assert -i(v, 'V1') == aprox(r['I1 [A]'])
    lineas = ['V1 s 0 dc 0 ac 10', 'R1 s a 4', 'Vm a m 0', 'C1 m 0 0.25', 'L1 a b 2', 'V2 b 0 dc 0 ac 6 -90']
    v = ac(spice, tmp_path, 'p1025', lineas, 2)
    assert i(v, 'Vm') == aprox(s.senoides(25)['io'].fasor)
    lineas = ['V1 s 0 dc 0 ac 10', 'R1 s a 2k', 'Vm a m 0', 'L1 m 0 0.4', 'C1 a b 1u', 'V2 b 0 dc 0 ac 20 -90']
    v = ac(spice, tmp_path, 'p1026', lineas, 1e3)
    assert i(v, 'Vm') * 1e3 == aprox(s.senoides(26)['io'].fasor)
    lineas = [fuente('V1', 's', '0', ang(40, 30)), 'L1 s a 10', 'C1 a 0 0.05', 'R1 a b 40', 'V2 b 0 dc 0 ac 50']
    v = ac(spice, tmp_path, 'p1027', lineas, 1)
    r = s.problema_10_27()
    assert (-i(v, 'V1'), i(v, 'V2')) == (aprox(r['I1 [A]']), aprox(r['I2 [A]']))
    lineas = [
        'V1 s 0 dc 0 ac 10',
        'R1 s x 1',
        'L1 x a 1',
        'C1 a y 1',
        'R2 y 0 1',
        'L2 a z 1',
        'R3 z b 1',
        'V2 b 0 dc 0 ac 20 -30',
    ]
    v = ac(spice, tmp_path, 'p1028', lineas, 4)
    assert -i(v, 'V1') == aprox(s.senoides(28)['i1'].fasor)
    assert i(v, 'V2') == aprox(s.senoides(28)['i2'].fasor)


def test_10_29_a_10_33(spice, tmp_path):
    lineas = [
        fuente('V1', 'bl', '0', ang(30, 20)),
        'R1 tl bl 3',
        'L1 tl m 4',
        'R2 m x 2',
        'L2 x 0 1',
        'R3 m tr 3',
        'L3 tr br 2',
        f'C1 br 0 {1 / 6!r}',
    ]
    v = ac(spice, tmp_path, 'p1029', lineas, 1)
    r = s.problema_10_29()
    assert -i(v, 'V1') == aprox(r['I1 [A]'])
    assert (v['tr'] - v['br']) / 2j == aprox(r['I2 [A]'])
    lineas = [
        'V1 s 0 dc 0 ac 120 90',
        'R1 s a 20',
        'L1 a 0 0.3',
        'L2 a b 0.4',
        'C1 b 0 50u',
        'L3 b c 0.2',
        'R2 c d 10',
        'V2 d 0 dc 0 ac 80',
    ]
    v = ac(spice, tmp_path, 'p1030', lineas, 100)
    assert v['b'] == aprox(s.senoides(30)['vo'].fasor)
    lineas = [
        fuente('V1', 's', '0', ang(100, 120)),
        'R1 s a 80',
        'C1 a 0 0.025',
        'L1 a x 60',
        'Vm x b 0',
        'C2 b 0 0.025',
        'R2 b c 20',
        fuente('V2', 'c', '0', ang(60, -30)),
    ]
    v = ac(spice, tmp_path, 'p1031', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_31()['Io [A]'])
    lineas = [fuente('I1', '0', 'a', ang(4, -30)), 'R1 a 0 2', 'L1 a b 4', 'E1 0 b a 0 3', 'C1 b x 0.5', 'Vm x 0 0']
    v = ac(spice, tmp_path, 'p1032', lineas, 1)
    r = s.problema_10_32()
    assert (v['a'], i(v, 'Vm')) == (aprox(r['Vo [V]']), aprox(r['Io [A]']))


def test_10_34_a_10_36(spice, tmp_path):
    lineas = [
        'V1 l 0 dc 0 ac 40 90',
        'R1 t l 5',
        'R2 l x 8',
        'C1 x m 0.5',
        'I1 m t dc 0 ac 3',
        'R3 m y 10',
        'L1 y 0 4',
        'Vm t w 0',
        'R4 w z 20',
        'L2 z 0 15',
    ]
    v = ac(spice, tmp_path, 'p1034', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_34()['Io [A]'])
    lineas = [
        'V1 p 0 dc 0 ac 20',
        'R1 p x 4',
        'L1 x q 2',
        'R2 p n 8',
        'I1 0 n dc 0 ac 4 -90',
        'R3 n y 1',
        f'C1 y q {1 / 3!r}',
        'Vm q w 0',
        'R4 w z 10',
        'C2 z 0 0.2',
    ]
    v = ac(spice, tmp_path, 'p1035', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_35()['Io [A]'])
    lineas = [
        'I1 p tl dc 0 ac 4 90',
        'L1 tl m 4',
        'R1 m n 2',
        f'C1 m tr {1 / 3!r}',
        'V1 tr 0 dc 0 ac 12',
        'R2 p n 2',
        'R3 n 0 2',
        'I2 p 0 dc 0 ac 2',
    ]
    v = ac(spice, tmp_path, 'p1036', lineas, 1)
    assert v['m'] - v['n'] == aprox(s.problema_10_36()['Vo [V]'])


def test_10_37_a_10_39(spice, tmp_path):
    z = [f'R{k} {a} x{k} 80' for k, (a, _) in enumerate((('t', 'm'), ('m', 'b'), ('t', 'b')))]
    z += [f'C{k} x{k} {b} {1 / 35!r}' for k, (_, b) in enumerate((('t', 'm'), ('m', '0'), ('t', '0')))]
    lineas = [
        fuente('V1', 'tl', 'ml', ang(120, -90)),
        fuente('V2', 'bl', 'ml', ang(120, -30)),
        'Va tl t 0',
        'Vb ml m 0',
        'Vc bl 0 0',
        *[linea.replace(' b ', ' 0 ') for linea in z],
    ]
    v = ac(spice, tmp_path, 'p1037', lineas, 1)
    r = s.problema_10_37()
    assert (i(v, 'Va'), i(v, 'Vb'), i(v, 'Vc')) == (aprox(r['I1 [A]']), aprox(r['I2 [A]']), aprox(r['I3 [A]']))
    lineas = [
        'V1 t r dc 0 ac 10 90',
        'I1 p t dc 0 ac 2',
        'R1 t c 2',
        'L1 p c 2',
        'C1 c r 0.25',
        'R2 p 0 1',
        'I2 0 c dc 0 ac 4',
        'R3 r 0 1',
    ]
    v = ac(spice, tmp_path, 'p1038', lineas, 1)
    assert -i(v, 'V1') == aprox(s.problema_10_38()['Io [A]'])
    lineas = [
        fuente('V1', 's', '0', ang(12, 64)),
        'R1 s a 20',
        f'C1 a b {1 / 15!r}',
        'L1 b c 16',
        'C2 c 0 0.04',
        'Vm b x 0',
        'R2 x 0 8',
        'R3 a c 10',
    ]
    v = ac(spice, tmp_path, 'p1039', lineas, 1)
    r = s.problema_10_39()
    assert -i(v, 'V1') == aprox(r['I1 [A]'])
    assert v['c'] / -25j == aprox(r['I2 [A]'])
    assert (v['a'] - v['c']) / 10 == aprox(r['I3 [A]'])
    assert i(v, 'Vm') == aprox(r['Ix [A]'])


# --- Sección 10.4: superposición ---


def por_frecuencia(spice, tmp_path, nombre, lineas, fuentes, medir):
    """Suma temporal de las respuestas: un .ac por fuente de ca y un .op si hay continua.

    lineas: la netlist con marcas {nombre} donde va el valor de ca de cada fuente; fuentes: {nombre: (fasor, ω)};
    medir(v) da la magnitud pedida de un resultado. Devuelve una función del tiempo.
    """
    terminos, constante = [], 0.0
    for activa, (valor, omega) in fuentes.items():
        nulas = {k: 'ac 0' for k in fuentes}
        valor = complex(valor)
        nulas[activa] = f'ac {abs(valor)!r} {math.degrees(cmath.phase(valor))!r}'
        netlist = [linea.format(**nulas) for linea in lineas]
        terminos.append((medir(ac(spice, tmp_path, f'{nombre}{activa}', netlist, omega)), omega))
    if any('dc ' in linea and 'dc 0 ' not in linea for linea in lineas):
        netlist = [linea.format(**{k: 'ac 0' for k in fuentes}) for linea in lineas]
        constante = medir(op(spice, tmp_path, f'{nombre}cc', netlist))

    def x(t):
        return constante + sum(np.real(a * np.exp(1j * w * t)) for a, w in terminos)

    return x, terminos


def comparar(x, y, omega_min):
    """Compara dos funciones del tiempo en dos períodos de la componente más lenta."""
    t = np.linspace(0, 4 * math.pi / omega_min, 401)
    assert y(t) == pytest.approx(x(t), abs=1e-6 * max(1.0, float(np.max(np.abs(x(t))))))


def test_10_40_y_10_41(spice, tmp_path):
    lineas = ['V1 s 0 dc 0 {V1}', 'R1 s a 4', 'Vm a m 0', 'L1 m 0 1', 'R2 a b 2', 'V2 b 0 dc 8 ac 0']
    x, _ = por_frecuencia(spice, tmp_path, 'p1040', lineas, {'V1': (10, 4)}, lambda v: i(v, 'Vm'))
    comparar(x, s.senoides(40)['io'], 4)
    assert s.senoides(40)['io'].constante == pytest.approx(4)
    lineas = ['V1 s 0 dc 0 {V1}', 'V2 s2 s dc 0 {V2}', 'C1 s2 o 0.25', 'R1 o 0 2']
    x, _ = por_frecuencia(spice, tmp_path, 'p1041', lineas, {'V1': (6, 2), 'V2': (ang(4, -90), 4)}, lambda v: v['o'])
    comparar(x, s.senoides(41)['vo'], 2)


def test_10_42_y_10_51(spice, tmp_path):
    lineas = [
        'V1 s 0 dc 0 {V1}',
        'L1 s a 10',
        'R1 a 0 50',
        'Vm a b 0',
        'C1 b 0 0.025',
        'R2 b c 60',
        'V2 c 0 dc 0 {V2}',
    ]
    _, terminos = por_frecuencia(
        spice, tmp_path, 'p1042', lineas, {'V1': (20, 1), 'V2': (ang(30, 45), 1)}, lambda v: i(v, 'Vm')
    )
    r = s.problema_10_42()
    assert terminos[0][0] == aprox(r["Io' [A]"])
    assert terminos[1][0] == aprox(r["Io'' [A]"])
    assert terminos[0][0] + terminos[1][0] == aprox(r['Io [A]']) == aprox(s.problema_10_51()['Io [A]'])


def test_10_43_a_10_45(spice, tmp_path):
    lineas = ['I1 0 a dc 0 {I1}', 'L1 a 0 4', 'V1 b 0 dc 0 {V1}', 'Vm b m 0', 'R1 m x 3', 'C1 x a 0.125']
    x, _ = por_frecuencia(
        spice, tmp_path, 'p1043', lineas, {'I1': (ang(5, 10), 2), 'V1': (ang(10, -60), 2)}, lambda v: i(v, 'Vm')
    )
    comparar(x, s.senoides(43)['ix'], 2)
    lineas = ['I1 0 a dc 0 {I1}', 'R1 a 0 16', 'R2 a m 20', 'L1 m b 5', 'V1 b 0 dc 0 {V1}']
    x, _ = por_frecuencia(
        spice, tmp_path, 'p1044', lineas, {'I1': (ang(12, 10), 6), 'V1': (ang(50, -90), 2)}, lambda v: v['a']
    )
    comparar(x, s.senoides(44)['vx'], 2)
    lineas = ['V1 s 0 dc 0 {V1}', 'R1 s b 20', 'V2 b c dc 0 {V2}', 'L1 c 0 0.3']
    x, _ = por_frecuencia(
        spice,
        tmp_path,
        'p1045',
        lineas,
        {'V1': (ang(16, 30), 10), 'V2': (ang(6, -90), 4)},
        lambda v: (v['s'] - v['b']) / 20,
    )
    comparar(x, s.senoides(45)['i'], 4)


def test_10_46_a_10_48(spice, tmp_path):
    lineas = [
        'V1 s 0 dc 0 {V1}',
        'R1 s a 6',
        f'C1 a 0 {1 / 12!r}',
        'I1 0 a dc 0 {I1}',
        'L1 a b 2',
        'V2 b 0 dc 10 ac 0',
    ]
    x, _ = por_frecuencia(spice, tmp_path, 'p1046', lineas, {'V1': (12, 3), 'I1': (ang(4, -90), 2)}, lambda v: v['a'])
    comparar(x, s.senoides(46)['vo'], 2)
    lineas = [
        'V1 s 0 dc 0 {V1}',
        'R1 s x 1',
        f'C1 x a {1 / 6!r}',
        'R2 a 0 2',
        'V2 b a dc 24 ac 0',
        'I1 0 b dc 0 {I1}',
        'L1 b c 2',
        'R3 c 0 4',
    ]
    x, _ = por_frecuencia(
        spice, tmp_path, 'p1047', lineas, {'V1': (ang(10, -120), 1), 'I1': (2, 3)}, lambda v: v['c'] / 4
    )
    comparar(x, s.senoides(47)['io'], 1)
    lineas = [
        'V1 s l dc 0 {V1}',
        'I1 0 l dc 0 {I1}',
        'C1 s t 20u',
        'L1 l m 40m',
        'R1 m t 80',
        'R2 m 0 60',
        'Vm r x 0',
        'R3 x t 100',
        'V2 r 0 dc 24 ac 0',
    ]
    x, _ = por_frecuencia(
        spice, tmp_path, 'p1048', lineas, {'V1': (50, 2000), 'I1': (ang(2, -90), 4000)}, lambda v: i(v, 'Vm') * 1e3
    )
    comparar(x, s.senoides(48)['io'], 2000)


# --- Sección 10.5: transformación de fuentes ---


def test_10_49_a_10_53(spice, tmp_path):
    lineas = ['R1 a 0 5', fuente('I1', '0', 'a', ang(8, -60)), 'R2 a b 3', 'L1 b y 5m', 'C1 y 0 1m']
    v = ac(spice, tmp_path, 'p1049', lineas, 200)
    assert (v['a'] - v['b']) / 3 == aprox(s.senoides(49)['i'].fasor)
    lineas = ['V1 s 0 dc 0 ac 5', 'R1 s a 20', 'C1 a 0 0.2u', 'L1 a b 0.4m', 'R2 b 0 80']
    v = ac(spice, tmp_path, 'p1050', lineas, 1e5)
    assert v['b'] == aprox(s.senoides(50)['vo'].fasor)
    lineas = [
        'V1 s 0 dc 0 ac 60',
        'R1 s x 2',
        'L1 x a 4',
        'R2 a 0 6',
        'C1 a b 0.5',
        'Vm b y 0',
        'R3 y z 4',
        f'C2 z 0 {1 / 3!r}',
        'I1 0 b dc 0 ac 5 90',
    ]
    v = ac(spice, tmp_path, 'p1052', lineas, 1)
    assert i(v, 'Vm') == aprox(s.problema_10_52()['Ix [A]'])
    lineas = ['V1 s 0 dc 0 ac 20', 'R1 s a 4', 'L1 a 0 2', f'C1 a b {1 / 3!r}', 'R2 b 0 2', 'L2 b c 4', 'C2 c 0 0.5']
    v = ac(spice, tmp_path, 'p1053', lineas, 1)
    assert v['c'] == aprox(s.problema_10_53()['Vo [V]'])


# --- Sección 10.6: equivalentes de Thevenin y Norton ---


def test_10_55_a_10_58(spice, tmp_path):
    redes = {
        'p1055a': (['V1 x 0 dc 0 ac 50 30', 'L1 x m 20', 'C1 m 0 0.1', 'R1 m a 10'], s.problema_10_55(), 'a) '),
        'p1055b': (['I1 0 m dc 0 ac 4', 'R1 m 0 8', 'C1 m a 0.2', 'L1 a 0 10'], s.problema_10_55(), 'b) '),
        'p1056a': (['I1 0 a dc 0 ac 2', 'R1 0 m 6', 'L1 m a 4', 'C1 m a 0.5'], s.problema_10_56(), 'a) '),
        'p1056b': (
            ['V1 x 0 dc 0 ac 120 45', 'R1 x m 30', 'R2 m 0 60', 'L1 m a 10', 'C1 a 0 0.2'],
            s.problema_10_56(),
            'b) ',
        ),
        'p1057': (
            ['V1 x 0 dc 0 ac 60 120', 'R1 x y 5', 'C1 y m 0.1', 'L1 m 0 20', 'R2 m a 2'],
            s.problema_10_57(),
            '',
        ),
        'p1058': (
            [fuente('I1', '0', 'a', ang(5, 45)), 'R1 a y 8', f'C1 y 0 {1 / 6!r}', 'L1 a 0 10'],
            s.problema_10_58(),
            '',
        ),
    }
    for nombre, (lineas, r, p) in redes.items():
        vth, zth = r[f'{p}Vth [V]'], r[f'{p}Zth [Ω]']
        if f'{p}IN [A]' in r:
            assert r[f'{p}IN [A]'] * zth == aprox(vth)
        comprobar_equivalente(spice, tmp_path, nombre, lineas, 'a', '0', vth, zth)


def test_10_59_a_10_61(spice, tmp_path):
    z = zin(spice, tmp_path, 'p1059', ['G1 0 m m b 0.2', 'L1 m 0 40', 'C1 m b 0.5', 'R1 b s 10'], 's')
    assert z == aprox(s.problema_10_59()['Zsal [Ω]']) == aprox(-6 + 38j)
    lineas = ['V1 x 0 dc 0 ac 20', 'R1 x c 10', 'L1 c 0 5', 'C1 c a 0.25', 'I1 0 a dc 0 ac 4', 'R2 a 0 4']
    r = s.problema_10_60()
    comprobar_equivalente(spice, tmp_path, 'p1060a', lineas, 'a', '0', r['a) Vth [V]'], r['a) Zth [Ω]'])
    comprobar_equivalente(spice, tmp_path, 'p1060b', lineas, 'c', 'a', r['b) Vth [V]'], r['b) Zth [Ω]'])
    lineas = ['I1 0 m dc 0 ac 2', 'Vm m y 0', f'C1 y 0 {1 / 3!r}', 'R1 m a 4', 'F1 0 a Vm 1.5']
    r = s.problema_10_61()
    comprobar_equivalente(spice, tmp_path, 'p1061', lineas, 'a', '0', r['Vth [V]'], r['Zth [Ω]'])


def test_10_62_a_10_64(spice, tmp_path):
    lineas = ['V1 x 0 dc 0 ac 12', 'Vm x y 0', 'R1 y m 4', 'C1 m 0 0.25', 'L1 m b 2', 'F1 m b Vm 3', 'C2 b 0 0.125']
    r = s.problema_10_62()
    comprobar_equivalente(spice, tmp_path, 'p1062', lineas, 'b', '0', r['Vth [V]'], r['Zth [Ω]'])
    v = ac(spice, tmp_path, 'p1062c', [*lineas, 'R5 b 0 2'], 1)
    assert v['b'] == aprox(s.senoides(62)['vo'].fasor)
    lineas = [fuente('I1', '0', 'm', ang(4, 30)), 'L1 m 0 10', 'R1 m 0 2k', 'C1 m a 5u']
    r = s.problema_10_63()
    comprobar_equivalente(spice, tmp_path, 'p1063', lineas, 'a', '0', r['IN [A]'] * r['ZN [Ω]'], r['ZN [Ω]'], 200)
    lineas = [fuente('I1', '0', 't', ang(3, 60)), 'R1 t a 60', 'L1 a 0 80', 'R2 t b 40', f'C1 b 0 {1 / 30!r}']
    r = s.problema_10_64()
    comprobar_equivalente(spice, tmp_path, 'p1064', lineas, 'a', 'b', r['IN [A]'] * r['ZN [Ω]'], r['ZN [Ω]'])


def test_10_65_a_10_68(spice, tmp_path):
    lineas = ['C1 tl 0 0.25', 'R1 tl m 2', 'V1 m tr dc 0 ac 5', 'C2 tr 0 0.5']
    r = s.problema_10_65()
    comprobar_equivalente(spice, tmp_path, 'p1065', lineas, 'm', '0', r['IN [A]'] * r['ZN [Ω]'], r['ZN [Ω]'], 2)
    v = ac(spice, tmp_path, 'p1065c', [*lineas, 'Vm m z 0', 'L1 z 0 4'], 2)
    assert i(v, 'Vm') == aprox(s.senoides(65)['io'].fasor)
    lineas = [
        fuente('I1', '0', 'p', ang(2, -90)),
        'R1 p 0 10',
        'C1 p x 10m',
        'V1 a x dc 0 ac 12',
        'L1 a 0 0.5',
        'G1 0 a p 0 2',
    ]
    r = s.problema_10_66()
    assert r['IN [A]'] * r['Zth [Ω]'] == aprox(r['Vth [V]'])
    comprobar_equivalente(spice, tmp_path, 'p1066', lineas, 'a', '0', r['Vth [V]'], r['Zth [Ω]'], 10)
    lineas = [
        fuente('V1', 't', '0', ang(60, 45)),
        'R1 t y 13',
        'C1 y l 0.2',
        'R2 t r 12',
        'R3 l 0 10',
        'R4 r z 8',
        'L1 z 0 6',
    ]
    r = s.problema_10_67()
    comprobar_equivalente(spice, tmp_path, 'p1067', lineas, 'l', 'r', r['Vth [V]'], r['Zth [Ω]'])
    lineas = [
        'V1 x 0 dc 0 ac 6 -90',
        'Vm x y 0',
        'R1 y p 4',
        f'E1 p 0 a 0 {1 / 3!r}',
        'F1 0 a Vm 4',
        'C1 a 0 0.05',
        'L1 a 0 1',
    ]
    r = s.problema_10_68()
    comprobar_equivalente(spice, tmp_path, 'p1068', lineas, 'a', '0', r['Vth [V]'], r['Zth [Ω]'], 10)


# --- Sección 10.7: amplificadores operacionales ---


def test_10_69_derivador(spice, tmp_path):
    r, c = 1e3, 1e-6
    omega = 1 / (r * c)
    v = ac(spice, tmp_path, 'p1069', ['V1 s 0 dc 0 ac 1 -90', 'C1 s n 1u', 'R1 n o 1k', ao('1', '0', 'n', 'o')], omega)
    assert v['o'] == aprox_ao(ang(1, 180))  # vo = −Vm cos ωt con Vm = 1
    assert s.h_10_69(r, c, omega) == aprox(-1j * omega * r * c)


def test_10_70_a_10_73(spice, tmp_path):
    lineas = ['V1 s 0 dc 0 ac 2', 'R1 s n 50k', 'R2 n o 100k', 'C1 n o 10n', ao('1', '0', 'n', 'o')]
    assert ac(spice, tmp_path, 'p1070', lineas, 4e4)['o'] == aprox_ao(s.senoides(70)['vo'].fasor)
    lineas = [fuente('V1', 's', '0', ang(8, 30)), ao('1', 's', 'n', 'o'), 'R1 o n 10k', 'C1 o n 0.5u', 'R2 n 0 2k']
    assert ac(spice, tmp_path, 'p1071', lineas, 2)['o'] == aprox_ao(s.senoides(71)['vo'].fasor)
    lineas = ['V1 s 0 dc 0 ac 4', 'R1 s a 50k', 'C1 a 0 1n', ao('1', 'a', 'o', 'o'), 'Vm o x 0', 'R2 x 0 100k']
    assert i(ac(spice, tmp_path, 'p1072', lineas, 1e4), 'Vm') * 1e6 == aprox_ao(s.senoides(72)['io'].fasor)
    lineas = ['V1 s 0 dc 0 ac 1', 'R1 s m 10k', 'R2 m p 20k', 'C2 p 0 20n', 'C1 m o 10n', ao('1', 'p', 'o', 'o')]
    v = ac(spice, tmp_path, 'p1073', lineas, 5000)
    assert 1 / -i(v, 'V1') / 1e3 == aprox_ao(s.problema_10_73()['Zen [kΩ]'])


def test_10_74_casos(spice, tmp_path):
    r1, c1, r2, c2 = 1e3, 1e-6, 4e3, 0.1e-6
    formula = {
        'ω = 0': -c1 / c2,
        'ω → ∞': -r2 / r1,
        'ω = 1/R1C1': -c1 / c2 * (1 + 1j * r2 * c2 / (r1 * c1)) / (1 + 1j),
        'ω = 1/R2C2': -c1 / c2 * (1 + 1j) / (1 + 1j * r1 * c1 / (r2 * c2)),
    }
    omegas = {'ω = 0': 1e-3, 'ω → ∞': 1e9, 'ω = 1/R1C1': 1 / (r1 * c1), 'ω = 1/R2C2': 1 / (r2 * c2)}
    for k, (caso, omega) in enumerate(omegas.items()):
        lineas = ['V1 s 0 dc 0 ac 1', 'R1 s x 1k', 'C1 x n 1u', 'R2 n y 4k', 'C2 y o 0.1u', ao('1', '0', 'n', 'o')]
        vo = ac(spice, tmp_path, f'p1074c{k}', lineas, omega)['o']
        assert vo == pytest.approx(formula[caso], rel=1e-4)
        assert s.h_10_74(r1, c1, r2, c2, omega) == pytest.approx(formula[caso], rel=1e-4)


def test_10_75_a_10_77(spice, tmp_path):
    lineas = [
        'V1 s 0 dc 0 ac 1',
        'C1 s m 1n',
        'C2 m p 1n',
        'R2 p 0 100k',
        'R1 m o 100k',
        ao('1', 'p', 'n', 'o'),
        'R4 n o 40k',
        'R3 n 0 20k',
    ]
    vo = ac(spice, tmp_path, 'p1075', lineas, 2000)['o']
    r = s.problema_10_75()
    assert abs(vo) == aprox_ao(r['ganancia |Vo/Vs|'])
    assert abs(math.degrees(cmath.phase(vo))) == pytest.approx(abs(r['desfase [°]']), abs=1e-3)
    lineas = [
        fuente('V1', 'x', '0', ang(2, 30)),
        'C1 x m 0.00025',
        'R1 m p 10k',
        'C2 p 0 0.0005',
        ao('1', 'p', 'o', 'o'),
        'Vm m y 0',
        'R2 y o 20k',
    ]
    v = ac(spice, tmp_path, 'p1076', lineas, 1)
    r = s.problema_10_76()
    assert v['o'] == aprox_ao(r['Vo [V]'])
    assert i(v, 'Vm') * 1e3 == aprox_ao(r['Io [mA]'])
    r1, c1, r2, c2, r3, omega = 1e3, 1e-6, 10e3, 10e-9, 2e3, 3000.0
    lineas = [
        'V1 s 0 dc 0 ac 1',
        'R1 s p 1k',
        'C1 p 0 1u',
        ao('1', 'p', 'n', 'o'),
        'R3 n 0 2k',
        'R2 n o 10k',
        'C2 n o 10n',
    ]
    vo = ac(spice, tmp_path, 'p1077', lineas, omega)['o']
    formula = (r2 + r3 + 1j * omega * r2 * r3 * c2) / (r3 * (1 + 1j * omega * r1 * c1) * (1 + 1j * omega * r2 * c2))
    assert vo == aprox_ao(formula)
    assert s.h_10_77(r1, c1, r2, c2, r3, omega) == aprox(formula)


def test_10_78_a_10_80(spice, tmp_path):
    lineas = [
        'V1 x 0 dc 0 ac 2 -90',
        'R1 x a 10k',
        'C1 a 0 0.25u',
        'C2 a p 0.5u',
        'R2 p 0 10k',
        ao('1', 'p', 'n', 'o'),
        'R3 n o 40k',
        'R4 n 0 20k',
        'R5 a o 20k',
    ]
    assert ac(spice, tmp_path, 'p1078', lineas, 400)['o'] == aprox_ao(s.senoides(78)['vo'].fasor)
    lineas = [
        'V1 x 0 dc 0 ac 5',
        'R1 x n1 10k',
        'R2 n1 o1 20k',
        'C1 n1 o1 0.1u',
        ao('1', '0', 'n1', 'o1'),
        'C2 o1 n2 0.2u',
        'R3 n2 o 40k',
        ao('2', '0', 'n2', 'o'),
    ]
    assert ac(spice, tmp_path, 'p1079', lineas, 1e3)['o'] == aprox_ao(s.senoides(79)['vo'].fasor)
    lineas = [
        fuente('V1', 's', '0', ang(4, -60)),
        'C1 s n1 0.1u',
        'R1 n1 o1 20k',
        'R2 n1 o 50k',
        ao('1', '0', 'n1', 'o1'),
        'R3 o1 n2 10k',
        'C2 n2 o 0.2u',
        ao('2', '0', 'n2', 'o'),
    ]
    assert ac(spice, tmp_path, 'p1080', lineas, 1e3)['o'] == aprox_ao(s.senoides(80)['vo'].fasor)


# --- Sección 10.8: análisis de ca con el simulador ---


def test_10_81_a_10_85(spice, tmp_path):
    lineas = [
        'V1 t m dc 0 ac 24',
        'I1 0 m dc 0 ac 4',
        'R1 m q 10',
        'C1 t r 0.5',
        'R2 r q 30',
        'L1 q 0 4',
        'R3 r s 25',
        'R4 s 0 40',
    ]
    assert ac(spice, tmp_path, 'p1081', lineas, 1)['s'] == aprox(s.problema_10_81()['Vo [V]'])
    lineas = ['I1 0 t dc 0 ac 2', 'R1 t r 2', 'R2 t 0 4', 'R3 t b 6', 'R4 b r 8', 'L1 b 0 10m', 'C1 r 0 4u']
    assert ac(spice, tmp_path, 'p1083', lineas, 1e3)['r'] == aprox(s.senoides(83)['vo'].fasor)
    lineas = ['C1 t a 0.5', 'I1 0 a dc 0 ac 3', 'L1 a b 4', 'G1 t b b 0 2', 'R1 b 0 1', 'R2 t 0 2']
    assert ac(spice, tmp_path, 'p1084', lineas, 1)['t'] == aprox(s.problema_10_84()['Vo [V]'])
    lineas = [
        'R1 t a 2',
        'I1 0 a dc 0 ac 2',
        'R2 a b 1',
        'G1 t b a b 0.25',
        'C1 b c 1',
        'L1 b 0 1',
        'R3 t c 1',
        'R4 c 0 2',
    ]
    v = ac(spice, tmp_path, 'p1085', lineas, 1)
    assert v['t'] - v['c'] == aprox(s.problema_10_85()['Vo [V]'])


def test_10_86_a_10_88(spice, tmp_path):
    lineas = [
        fuente('V1', '1', '0', ang(60, 30)),
        'L1 1 2 10',
        'C1 2 0 0.25',
        'L2 2 3 10',
        'C2 3 0 0.25',
        'R1 1 3 8',
        'I1 0 3 dc 0 ac 4',
    ]
    v = ac(spice, tmp_path, 'p1086', lineas, 1)
    r = s.problema_10_86()
    assert [v['1'], v['2'], v['3']] == [aprox(r['V1 [V]']), aprox(r['V2 [V]']), aprox(r['V3 [V]'])]
    lineas = [
        'I1 0 1 dc 0 ac 4',
        'R1 1 0 8',
        'C1 1 m 0.25',
        'R2 m 2 2',
        'L1 2 0 6',
        'R3 2 3 1',
        'C2 3 0 0.5',
        'I2 3 0 dc 0 ac 2',
        'L2 1 3 10',
    ]
    v = ac(spice, tmp_path, 'p1087', lineas, 1)
    r = s.problema_10_87()
    assert [v['1'], v['2'], v['3']] == [aprox(r['V1 [V]']), aprox(r['V2 [V]']), aprox(r['V3 [V]'])]
    lineas = [
        'V1 x 0 dc 0 ac 6',
        'R1 x y 4',
        'C1 y a 20m',
        'Vm a z 0',
        'E1 z 0 c 0 0.5',
        'F1 b 0 Vm 4',
        'R2 b 0 10',
        'L1 b c 2',
        'C2 c 0 25m',
    ]
    v = ac(spice, tmp_path, 'p1088', lineas, 4)
    assert v['c'] == aprox(s.senoides(88)['vo'].fasor)
    assert i(v, 'Vm') == aprox(s.senoides(88)['io'].fasor)


# --- Sección 10.9: aplicaciones ---


@pytest.mark.parametrize(
    ('r1', 'r2', 'r3', 'r4', 'c', 'omega'), [(1e3, 1e3, 1e3, 1e3, 1e-6, 1e3), (2e3, 1e3, 3e3, 1.5e3, 0.1e-6, 2e3)]
)
def test_10_89_simulador_de_inductancia(spice, tmp_path, r1, r2, r3, r4, c, omega):
    lineas = [
        'V1 n5 0 dc 0 ac 1',
        f'R1 0 n1 {r1!r}',
        f'R2 n1 n2 {r2!r}',
        f'R3 n2 n3 {r3!r}',
        f'C1 n3 n4 {c!r}',
        f'R4 n4 n5 {r4!r}',
        ao('1', 'n5', 'n1', 'n2'),
        ao('2', 'n5', 'n3', 'n4'),
    ]
    v = ac(spice, tmp_path, f'p1089w{int(omega)}', lineas, omega)
    leq = r1 * r3 * r4 / r2 * c
    assert 1 / -i(v, 'V1') == aprox_ao(1j * omega * leq)
    if omega == 1e3:
        assert s.problema_10_89()['ejemplo Zen [Ω]'] == aprox(1j * omega * leq)


def test_10_90_puente_de_wien(spice, tmp_path):
    r, c = 1e3, 1e-6
    lineas = ['V1 t 0 dc 0 ac 1', 'R1 t x 1k', 'C1 x l 1u', 'R2 l 0 1k', 'C2 l 0 1u', 'R3 t q 2k', 'R4 q 0 1k']
    v = ac(spice, tmp_path, 'p1090', lineas, 1 / (r * c))
    assert v['l'] == aprox(s.problema_10_90()['VL/Vi en f0'])
    assert abs((v['l'] - v['q']).imag) < 1e-9
    assert s.problema_10_90()['Av'] * v['l'] == aprox(1)
    for omega in (500.0, 2000.0):
        v = ac(spice, tmp_path, f'p1090w{int(omega)}', lineas, omega)
        x = omega * r * c
        assert v['l'] == aprox(1 / (3 + 1j * (x - 1 / x))) == aprox(s.h_10_90(r, c, omega))
        assert abs(v['l'].imag) > 1e-3


def test_10_91_y_10_92_osciladores(spice, tmp_path):
    r = s.problema_10_91()
    omega0 = 2 * math.pi * r['a) f0 [kHz]'] * 1e3
    lineas = ['V1 o 0 dc 0 ac 1', 'L1 o x 0.4m', 'C1 x y 2n', f'R1 y p {r["b) R [kΩ]"] * 1e3!r}', 'R2 p 0 10k']
    beta = ac(spice, tmp_path, 'p1091', lineas, omega0)['p']
    assert 5 * beta == aprox(1)  # ganancia de lazo unitaria y real en f0
    w = 1.1 * omega0
    beta_fuera = ac(spice, tmp_path, 'p1091b', lineas, w)['p']
    assert beta_fuera == aprox(10e3 / (50e3 + 1j * (w * 0.4e-3 - 1 / (w * 2e-9))))
    assert abs(beta_fuera.imag) > 1e-4  # fuera de f0 la realimentación ya no es real
    r = s.problema_10_92()
    omega0 = 2 * math.pi * r['b) f0 [MHz]'] * 1e6
    lineas = ['V1 o 0 dc 0 ac 1', f'R1 o p {r["a) Ro [kΩ]"] * 1e3!r}', 'L1 p 0 10u', 'C1 p 0 2n', 'R2 p 0 10k']
    beta = ac(spice, tmp_path, 'p1092', lineas, omega0)['p']
    assert 11 * beta == aprox(1)


def lazo_colpitts(omega, inductancia, c1, c2, ri, ro, k):
    """Ganancia de lazo del Colpitts: inversor de ganancia −k con resistencia de salida ro."""
    zc1, zc2, zl = 1 / (1j * omega * c1), 1 / (1j * omega * c2), 1j * omega * inductancia
    zp = 1 / (1 / zc2 + 1 / ri)
    zin = 1 / (1 / zc1 + 1 / (zl + zp))
    return -k * zin / (ro + zin) * zp / (zp + zl)


def lazo_hartley(omega, l1, l2, capacitancia, ri, ro, k):
    """Ganancia de lazo del Hartley, con la misma estructura que el Colpitts."""
    zl1, zl2, zc = 1j * omega * l1, 1j * omega * l2, 1 / (1j * omega * capacitancia)
    zp = 1 / (1 / zl2 + 1 / ri)
    zin = 1 / (1 / zl1 + 1 / (zc + zp))
    return -k * zin / (ro + zin) * zp / (zp + zc)


def test_10_93_colpitts(spice, tmp_path):
    inductancia, c1, c2 = 1e-3, 10e-9, 40e-9
    ct = c1 * c2 / (c1 + c2)
    omega0 = 1 / math.sqrt(inductancia * ct)
    raiz = brentq(lambda w: lazo_colpitts(w, inductancia, c1, c2, 1e9, 100, 1).imag, 0.8 * omega0, 1.2 * omega0)
    assert raiz == pytest.approx(omega0, rel=1e-6)
    assert lazo_colpitts(omega0, inductancia, c1, c2, 1e9, 100, c2 / c1).real == pytest.approx(1, rel=1e-6)
    lineas = ['Vt t 0 dc 0 ac 1', 'E1 e 0 t 0 -1', 'Ro e y 100', 'C1 y 0 10n', 'L1 y x 1m', 'C2 x 0 40n', 'Ri x 0 1e9']
    vx = ac(spice, tmp_path, 'p1093', lineas, omega0)['x']
    assert vx == pytest.approx(c1 / c2, rel=1e-5)


def test_10_94_diseno_colpitts():
    r = s.problema_10_94()
    inductancia, c1, c2 = r['L [mH]'] * 1e-3, r['C1 [nF]'] * 1e-9, r['C2 [nF]'] * 1e-9
    ri, k = r['Ri [kΩ]'] * 1e3, r['Rf [kΩ]'] / r['Ri [kΩ]']
    omega = brentq(lambda w: lazo_colpitts(w, inductancia, c1, c2, ri, 100, k).imag, 2e5, 4e5)
    assert omega / (2 * math.pi) == pytest.approx(50e3, rel=2e-3)
    assert lazo_colpitts(omega, inductancia, c1, c2, ri, 100, k).real > 1


def test_10_95_hartley():
    l1, l2, capacitancia = 1e-3, 3e-3, 10e-9
    omega0 = 1 / math.sqrt(capacitancia * (l1 + l2))
    raiz = brentq(lambda w: lazo_hartley(w, l1, l2, capacitancia, 1e9, 100, 1).imag, 0.8 * omega0, 1.2 * omega0)
    assert raiz == pytest.approx(omega0, rel=1e-6)
    assert lazo_hartley(omega0, l1, l2, capacitancia, 1e9, 100, l1 / l2).real == pytest.approx(1, rel=1e-6)


def test_10_96_oscilador(spice, tmp_path):
    r, inductancia = 1e3, 10e-3
    lineas = ['V1 o 0 dc 0 ac 1', 'L1 o m 10m', 'R1 m 0 1k', 'R2 m v 1k', 'L2 v 0 10m']
    for omega in (r / inductancia, 3e4, 4e5):
        v2 = ac(spice, tmp_path, f'p1096w{int(omega)}', lineas, omega)['v']
        formula = 1 / (3 + 1j * (omega * inductancia / r - r / (omega * inductancia)))
        assert v2 == aprox(formula) == aprox(s.h_10_96(r, inductancia, omega))
        if omega == r / inductancia:  # en f0 = R/2πL la realimentación es real y vale 1/3
            assert v2 == aprox(1 / 3)
