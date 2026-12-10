"""Pruebas de las soluciones del capítulo 12: completitud, forma y una comprobación independiente de cada problema.

1. Circuitos: cada uno se vuelve a escribir completo, con las tres fases, como netlist de ngspice y se resuelve con
   un .ac de un solo punto (ω = 1 rad/s cuando la figura da impedancias: jX → L = X H, −jX → C = 1/X F; 60 Hz con
   los valores de L y C cuando los da). Las magnitudes son rms en todas partes. Una fuente en delta lleva 1 µΩ en
   serie con cada fuente (si no, el lazo de fuentes es singular) y uno de sus vértices es el nodo 0. Las corrientes
   de rama se miden con fuentes de 0 V en serie (Vm…); ngspice da la corriente de una fuente entrando por su
   borne +, de modo que la corriente que la fuente entrega es −i(V) y es ésa la que se conjuga en S = V·I*.
   En los circuitos balanceados, la simulación completa se compara con el equivalente por fase del módulo.
2. Potencias: se calculan con las tensiones y corrientes simuladas, S = V·I*, rama por rama.
3. Problemas dados por potencias (kVA, fp): se arma la carga Z = Vp²/(S/3)* que corresponde a los datos, se simula
   y se comprueba que la respuesta del módulo reproduce lo pedido.
4. Wattímetros: cada lectura es Re(V·I*) con la tensión y la corriente simuladas; su suma es la P total y, en las
   cargas balanceadas, √3 veces su diferencia es la Q total.
5. Desbalanceados sin neutro: además de ngspice, la fórmula de Millman escrita aquí de nuevo.
"""

import cmath
import inspect
import math
import re

import numpy as np
import pytest
import soluciones_cap12 as s

R3 = math.sqrt(3.0)
W60 = 2 * math.pi * 60


def ang(modulo, angulo_grados):
    """Fasor en forma polar (repetido aquí para no depender del módulo)."""
    return complex(modulo * np.exp(1j * math.radians(angulo_grados)))


def terna(va, secuencia='abc'):
    """Tres fasores balanceados a partir de va."""
    g = -120 if secuencia == 'abc' else 120
    return va, va * ang(1, g), va * ang(1, -g)


def aprox(x, rel=1e-6, abs=1e-9):
    """Tolerancia de las simulaciones de ngspice y de las comprobaciones numéricas."""
    return pytest.approx(x, rel=rel, abs=abs)


def s_de(potencia_aparente, fp, adelanto=False):
    """Potencia compleja de |S| y fp."""
    angulo = math.degrees(math.acos(fp))
    return ang(potencia_aparente, -angulo if adelanto else angulo)


# --- Completitud y forma de los resultados ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_12_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 88))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_12_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '*' not in clave
        if clave not in ('metodo', 'nota'):  # en los textos, el generador escapa las barras de los módulos |x|
            assert '|' not in str(valor)
        if isinstance(valor, (float, complex)):
            assert cmath.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


# --- Netlists ---


def ac(spice, tmp_path, nombre, lineas, omega=1.0):
    """Corre un .ac de un punto a la pulsación dada; devuelve las tensiones de nodo y corrientes de rama."""
    f = omega / (2 * math.pi)
    ruta = tmp_path / f'{nombre}.cir'
    texto = [nombre, '.options rshunt=1e12', *lineas, f'.ac lin 1 {f!r} {f!r}', '.end', '']
    ruta.write_text('\n'.join(texto), encoding='utf-8')
    return spice(ruta)


def fuente(nombre, mas, menos, v):
    """Línea de una fuente de tensión de ca con el fasor v (rms)."""
    v = complex(v)
    return f'{nombre} {mas} {menos} dc 0 ac {abs(v)!r} {math.degrees(cmath.phase(v))!r}'


def estrella(va, vb=None, vc=None, nodos=('a', 'b', 'c'), neutro='0'):
    """Fuente en estrella: tres fuentes Va, Vb, Vc de los nodos al neutro (abc a partir de va si no se dan)."""
    if vb is None:
        va, vb, vc = terna(va)
    return [fuente(f'V{x}', nodo, neutro, v) for x, nodo, v in zip('abc', nodos, (va, vb, vc), strict=True)]


def delta(vab, vbc=None, vca=None, nodos=('a', 'b', '0'), zs=1e-6):
    """Fuente en delta: Vab, Vbc, Vca, cada una con zs en serie (1 µΩ salvo que la fuente tenga impedancia)."""
    if vbc is None:
        vab, vbc, vca = terna(vab)
    a, b, c = nodos
    lineas = []
    for nombre, mas, menos, v in (('Vab', a, b, vab), ('Vbc', b, c, vbc), ('Vca', c, a, vca)):
        lineas += [fuente(nombre, mas, f'q{nombre}', v), *impedancia(f's{nombre}', f'q{nombre}', menos, zs)]
    return lineas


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


def rama(nombre, a, b, z=0, omega=1.0):
    """Impedancia z entre a y b con un amperímetro de 0 V (Vm<nombre>) que mide la corriente de a hacia b."""
    if z == 0:
        return [f'Vm{nombre} {a} {b} 0']
    return [f'Vm{nombre} {a} m{nombre} 0', *impedancia(nombre, f'm{nombre}', b, z, omega)]


def i(v, nombre):
    """Corriente medida por el amperímetro Vm<nombre>, en su sentido de a hacia b."""
    return v[f'vm{nombre.lower()}#branch']


def entregada(v, nombre):
    """Corriente que la fuente entrega por su borne + (ngspice la da entrando por el +)."""
    return -v[f'{nombre.lower()}#branch']


def tension(v, a, b='0'):
    """Tensión entre dos nodos de la simulación."""
    return v.get(a.lower(), 0j) - v.get(b.lower(), 0j)


def lineas_y_carga_y(zl, zc, omega=1.0, neutro=None, nodos=('a', 'b', 'c')):
    """Líneas con amperímetros (La, Lb, Lc) e impedancia zl hacia xa, xb, xc, y una estrella zc a xn."""
    texto = []
    for x, nodo in zip('abc', nodos, strict=True):
        texto += rama(f'L{x}', nodo, f'x{x}', zl, omega)
        texto += rama(f'Y{x}', f'x{x}', 'xn', zc, omega)
    if neutro is not None:
        texto += rama('N', 'xn', '0', neutro, omega)
    return texto


def carga_delta(zab, zbc=None, zca=None, omega=1.0, nodos=('xa', 'xb', 'xc')):
    """Delta con amperímetros AB, BC, CA que miden IAB, IBC, ICA."""
    zbc = zab if zbc is None else zbc
    zca = zab if zca is None else zca
    a, b, c = nodos
    return [*rama('AB', a, b, zab, omega), *rama('BC', b, c, zbc, omega), *rama('CA', c, a, zca, omega)]


def potencia_ramas(v, ramas):
    """S total de las ramas [(nombre, a, b)]: Σ V·I* con la tensión y la corriente simuladas."""
    return sum(tension(v, a, b) * i(v, nombre).conjugate() for nombre, a, b in ramas)


DELTA = [('AB', 'xa', 'xb'), ('BC', 'xb', 'xc'), ('CA', 'xc', 'xa')]
ESTRELLA = [('Ya', 'xa', 'xn'), ('Yb', 'xb', 'xn'), ('Yc', 'xc', 'xn')]


def lineas(v):
    """Las tres corrientes de línea medidas en La, Lb, Lc."""
    return i(v, 'La'), i(v, 'Lb'), i(v, 'Lc')


def millman(tensiones, impedancias):
    """VNn de una estrella sin neutro (escrito de nuevo aquí)."""
    y = [1 / z for z in impedancias]
    return sum(v * yy for v, yy in zip(tensiones, y, strict=True)) / sum(y)


# --- Sección 12.2: tensiones trifásicas balanceadas ---


def test_12_1_a_12_3_ternas():
    r = s.problema_12_1()
    for p, giro in (('a) ', -120), ('b) ', 120)):
        van, vbn, vcn = r[p + 'Van [V]'], r[p + 'Vbn [V]'], r[p + 'Vcn [V]']
        assert van - vbn == aprox(400)
        assert vbn / van == aprox(ang(1, giro)) and vcn / vbn == aprox(ang(1, giro))
    r = s.problema_12_2()
    van, vbn, vcn = ang(160, 30), r['Vbn [V]'], ang(160, -90)
    assert r['secuencia'] == 'acb' and van + vbn + vcn == aprox(0, abs=1e-9)
    assert vbn / van == aprox(ang(1, 120))  # en acb, b adelanta 120° a a
    r = s.problema_12_3()
    van, vbn, vcn = r['Van [V]'], ang(208, 130), ang(208, 10)
    assert r['secuencia'] == 'abc' and van + vbn + vcn == aprox(0, abs=1e-9)
    assert vbn / van == aprox(ang(1, -120))


def test_12_4(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1204', [*estrella(200 / R3), *lineas_y_carga_y(0, ang(40, 30))])
    r = s.problema_12_4()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert abs(tension(v, 'xa', 'xb')) == aprox(200)


def test_12_5_muestreo():
    t = np.linspace(0, 10, 2001)
    van = 150 * np.cos(t + math.radians(32))
    vbn = 150 * np.cos(t - math.radians(88))
    vcn = 150 * np.cos(t + math.radians(152))
    r = s.problema_12_5()
    patron = re.compile(r'^\$([\d.]+)\\cos\(\\omega t(?: ([+-]) ([\d.]+)\^\\circ)?\)\$$')
    for clave, esperado in (('vAB(t) [V]', van - vbn), ('vBC(t) [V]', vbn - vcn), ('vCA(t) [V]', vcn - van)):
        m = patron.match(r[clave])
        assert m, r[clave]
        fase = float(m[3] or 0) * (-1 if m[2] == '-' else 1)
        assert float(m[1]) * np.cos(t + math.radians(fase)) == pytest.approx(esperado, abs=0.1)


# --- Sección 12.3: estrella-estrella ---


def test_12_6(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1206', [*estrella(220), *lineas_y_carga_y(0, 10 + 5j)])
    r = s.problema_12_6()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert tension(v, 'a', 'b') == aprox(r['Vab [V]'])
    assert tension(v, 'b', 'c') == aprox(r['Vbc [V]'])
    assert tension(v, 'c', 'a') == aprox(r['Vca [V]'])
    assert tension(v, 'xa', 'xn') == aprox(r['VAN [V]'])
    assert tension(v, 'xc', 'xn') == aprox(r['VCN [V]'])


def test_12_7(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1207', [*estrella(440), *lineas_y_carga_y(0, 6 - 8j)])
    r = s.problema_12_7()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))


def test_12_8(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1208', [*estrella(ang(100, 20)), *lineas_y_carga_y(0.6 + 1.2j, 10 + 14j)])
    r = s.problema_12_8()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert tension(v, 'xb', 'xn') == aprox(r['VBN [V]'])


def test_12_9(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1209', [*estrella(120), *lineas_y_carga_y(1 + 2j, 19 + 13j, neutro=0)])
    r = s.problema_12_9()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert abs(i(v, 'N')) < 1e-6 and r['In [A]'] == 0


def circuito_12_10():
    va, vb, vc = terna(220)
    return [
        *estrella(220),
        *rama('La', 'a', 'xa', 2),
        *rama('Lb', 'b', 'xb', 2),
        *rama('Lc', 'c', 'xc', 2),
        *impedancia('A', 'xa', 'xn', 25 - 10j),
        *impedancia('B', 'xb', 'xn', 20),
        *impedancia('C', 'xc', 'xn', 10 + 5j),
        *rama('N', 'xn', '0'),
    ]


@pytest.mark.parametrize('n', [10, 58])
def test_12_10_y_12_58(spice, tmp_path, n):
    v = ac(spice, tmp_path, f'p12{n}', circuito_12_10())
    r = getattr(s, f'problema_12_{n}')()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert i(v, 'N') == aprox(r['In [A]'])


# --- Sección 12.4: estrella-delta ---


def test_12_11_y_12_72_vatimetros(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1211', [*estrella(120), *lineas_delta(0), *carga_delta(2 - 3j)])
    r = s.problema_12_11()
    ia, _, ic = lineas(v)
    assert ia == aprox(r['Ia [A]']) and abs(ia) == aprox(r['IL [A]'])
    assert i(v, 'AB') == aprox(r['IAB [A]'])
    assert abs(tension(v, 'a', 'b')) == aprox(r['VL [V]'])
    w1, w2 = (tension(v, 'a', 'b') * ia.conjugate()).real, (tension(v, 'c', 'b') * ic.conjugate()).real
    st = potencia_ramas(v, DELTA)
    r = s.problema_12_72()
    assert (r['W1 [W]'], r['W2 [W]']) == aprox((w1, w2))
    assert r['P [W]'] == aprox(st.real)
    assert R3 * (w2 - w1) == aprox(st.imag)


def test_12_12(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1212', [*estrella(110), *lineas_delta(0), *carga_delta(ang(60, 45))])
    r = s.problema_12_12()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))


def lineas_delta(zl, omega=1.0, nodos=('a', 'b', 'c')):
    """Tres líneas con amperímetros La, Lb, Lc e impedancia zl hacia xa, xb, xc."""
    return [linea for x, n in zip('abc', nodos, strict=True) for linea in rama(f'L{x}', n, f'x{x}', zl, omega)]


def test_12_13(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1213', [*estrella(110), *lineas_delta(2), *carga_delta(9 - 6j)])
    r = s.problema_12_13()
    assert lineas(v)[0] == aprox(r['Ia [A]'])
    assert potencia_ramas(v, DELTA).real == aprox(r['P [W]'])


def test_12_14_prevista_y_literal(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1214', [*estrella(100), *lineas_delta(1 + 2j), *carga_delta(12 + 2j)])
    r = s.problema_12_14()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    # La figura tal cual: la fuente b con el + en n, su borne − unido al vértice C, y su 1 + j2 Ω entre C y B.
    literal = [
        fuente('Va', 'a', '0', 100),
        fuente('Vb', '0', 'xc', ang(100, -120)),
        fuente('Vc', 'c', '0', ang(100, 120)),
        *rama('La', 'a', 'xa', 1 + 2j),
        *rama('Lc', 'c', 'xc', 1 + 2j),
        *rama('Lb', 'xc', 'xb', 1 + 2j),
        *carga_delta(12 + 2j),
    ]
    v = ac(spice, tmp_path, 'p1214l', literal)
    assert i(v, 'La') == aprox(r['literal: Ia [A]'])
    assert v['vb#branch'] == aprox(r['literal: Ib [A]'])  # entra por el + (n) y sale por el − hacia C
    assert -v['vc#branch'] == aprox(r['literal: Ic [A]'])


def test_12_15_y_12_43(spice, tmp_path):
    texto = [*estrella(210 / R3), *lineas_y_carga_y(1 + 1j, 12 + 5j), *carga_delta(24 - 30j)]
    v = ac(spice, tmp_path, 'p1215', texto)
    r = s.problema_12_15()
    assert lineas(v)[0] == aprox(r['Ia [A]'])
    assert abs(tension(v, 'a', 'b')) == aprox(210)
    assert potencia_ramas(v, DELTA + ESTRELLA) == aprox(s.problema_12_43()['S cargas [VA]'])


def test_12_16_y_12_17_delta_reconstruida(spice, tmp_path):
    r = s.problema_12_16()
    z = r['b) Z [Ω]']
    texto = [*estrella(ang(110 / R3, -30)), *lineas_delta(0), *carga_delta(z)]
    v = ac(spice, tmp_path, 'p1216', texto)
    assert -i(v, 'CA') == aprox(ang(10, -30))  # IAC
    assert lineas(v) == aprox((r['a) Ia [A]'], r['a) Ib [A]'], r['a) Ic [A]']))
    r = s.problema_12_17()
    vab = r['IAB [A]'] * 10  # una delta de 10 Ω cualquiera con esas corrientes
    v = ac(spice, tmp_path, 'p1217', [*estrella(vab / ang(R3, 30)), *lineas_delta(0), *carga_delta(10)])
    assert i(v, 'La') == aprox(ang(10, -25))
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))


def test_12_18(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1218', [*estrella(ang(400, 60)), *lineas_delta(0), *carga_delta(12 + 9j)])
    r = s.problema_12_18()
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))


# --- Sección 12.5: delta-delta ---


@pytest.mark.parametrize(('n', 'vl', 'z'), [(19, 173, 30 + 10j), (20, 210, 12 + 9j)])
def test_12_19_y_12_20(spice, tmp_path, n, vl, z):
    v = ac(spice, tmp_path, f'p12{n}', [*delta(vl), *lineas_delta(0, nodos=('a', 'b', '0')), *carga_delta(z)])
    r = getattr(s, f'problema_12_{n}')()
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))


def test_12_21(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1221', [*delta(230), *lineas_delta(0, nodos=('a', 'b', '0')), *carga_delta(10 + 8j)])
    r = s.problema_12_21()
    assert -i(v, 'CA') == aprox(r['a) IAC [A]'])
    assert i(v, 'Lb') == aprox(r['b) Ib [A]'])


def test_12_22(spice, tmp_path):
    texto = [*delta(208), *lineas_y_carga_y(2, s.ZY_12_22, nodos=('a', 'b', '0')), *carga_delta(12 - 15j)]
    v = ac(spice, tmp_path, 'p1222', texto)
    r = s.problema_12_22()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))


def test_12_23_vatimetros(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1223', [*estrella(ang(202 / R3, -30)), *lineas_delta(0), *carga_delta(ang(25, 60))])
    r = s.problema_12_23()
    ia, _, ic = lineas(v)
    w1 = (tension(v, 'xa', 'xb') * ia.conjugate()).real
    w2 = (tension(v, 'xc', 'xb') * ic.conjugate()).real
    st = potencia_ramas(v, DELTA)
    assert abs(ia) == aprox(r['a) IL [A]'])
    assert (r['b) W1 (línea A) [W]'], r['b) W2 (línea C) [W]']) == aprox((w1, w2), abs=1e-6)
    assert r['b) P [W]'] == aprox(st.real)
    assert R3 * (w2 - w1) == aprox(st.imag)


def test_12_24(spice, tmp_path):
    vab = ang(416, 30)
    v = ac(
        spice,
        tmp_path,
        'p1224',
        [*delta(vab), *lineas_delta(1 + 1j, nodos=('a', 'b', '0')), *carga_delta(ang(60, 30))],
    )
    r = s.problema_12_24()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))
    # Por simetría, la fuente Vab entrega por su borne + (a) la misma corriente de fase que recorre AB. Con 1 µΩ
    # la corriente que circula por el lazo de fuentes queda al nivel del redondeo de ngspice; con 1 mΩ en cada
    # fuente está bien condicionada y cambia las corrientes en menos de 1e-4.
    v = ac(
        spice,
        tmp_path,
        'p1224b',
        [*delta(vab, zs=1e-3), *lineas_delta(1 + 1j, nodos=('a', 'b', '0')), *carga_delta(ang(60, 30))],
    )
    assert entregada(v, 'Vab') == aprox(r['IAB [A]'], rel=1e-4)


# --- Sección 12.6: delta-estrella ---


def test_12_25(spice, tmp_path):
    texto = [
        *delta(ang(440, 10), ang(440, -110), ang(440, 130)),
        *lineas_y_carga_y(3 + 2j, 10 - 8j, nodos=('a', 'b', '0')),
    ]
    v = ac(spice, tmp_path, 'p1225', texto)
    r = s.problema_12_25()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))


def test_12_26_y_12_27(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1226', [*delta(125), *lineas_y_carga_y(0, 24 - 15j, nodos=('a', 'b', '0'))])
    r = s.problema_12_26()
    assert lineas(v) == aprox((r['IaA [A]'], r['IbB [A]'], r['IcC [A]']))
    v = ac(spice, tmp_path, 'p1227', [*delta(208), *lineas_y_carga_y(2 + 1j, 6 + 4j, nodos=('a', 'b', '0'))])
    r = s.problema_12_27()
    assert tension(v, 'xa', 'xb') == aprox(r['VAB [V]'])
    assert abs(tension(v, 'xb', 'xc')) == aprox(r['VL carga [V]'])


def test_12_28(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1228', [*estrella(ang(440 / R3, -30)), *lineas_y_carga_y(0, ang(25, 30))])
    r = s.problema_12_28()
    assert tension(v, 'a', 'b') == aprox(440)
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert tension(v, 'xc', 'xn') == aprox(r['VCN [V]'])


# --- Sección 12.7: potencia en un sistema balanceado ---


def s_fuentes(v, nombres=('Va', 'Vb', 'Vc'), nodos=('a', 'b', 'c'), neutro='0'):
    """Potencia compleja que entregan las fuentes: Σ V·conj(I), con I la corriente que sale del borne +."""
    return sum(tension(v, n, neutro) * entregada(v, f).conjugate() for f, n in zip(nombres, nodos, strict=True))


def z_de_s(vp, s_fase):
    """Impedancia que absorbe la potencia compleja s_fase con la tensión vp: Z = |V|²/conj(S)."""
    return abs(vp) ** 2 / complex(s_fase).conjugate()


def test_12_29(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1229', [*estrella(120), *lineas_delta(0.4 + 1.2j), *carga_delta(51 + 45j)])
    assert potencia_ramas(v, DELTA) == aprox(s.problema_12_29()['S carga [VA]'])


def test_12_30(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1230', [*estrella(208 / R3), *lineas_y_carga_y(0, ang(30, 45), neutro=0)])
    assert potencia_ramas(v, ESTRELLA).real == aprox(s.problema_12_30()['P [W]'])


def test_12_31_capacitor_minimiza_la_corriente(spice, tmp_path):
    r = s.problema_12_31()
    base = [*estrella(240 / R3), *lineas_delta(0, W60), *carga_delta(r['a) Zp [Ω]'], omega=W60)]
    v = ac(spice, tmp_path, 'p1231', base, W60)
    for nombre, a, b in DELTA:
        assert tension(v, a, b) * i(v, nombre).conjugate() == aprox(6000 + 4500j)
    assert abs(i(v, 'La')) == aprox(r['b) IL [A]'])
    corriente = {}
    for factor in (0.99, 1.0, 1.01):
        c = r['c) C [F]'] * factor
        capacitores = [f'Cp{n} {a} {b} {c!r}' for n, a, b in DELTA]
        v = ac(spice, tmp_path, f'p1231c{int(factor * 100)}', [*base, *capacitores], W60)
        corriente[factor] = abs(i(v, 'La'))
    assert corriente[1.0] < corriente[0.99] and corriente[1.0] < corriente[1.01]
    assert corriente[1.0] == aprox(3 * 6000 / (R3 * 240))  # fp unitario


def test_12_32(spice, tmp_path):
    r = s.problema_12_32()
    v = ac(spice, tmp_path, 'p1232', [*estrella(ang(240 / R3, -30)), *lineas_y_carga_y(0, r['a) ZY [Ω]'], W60)], W60)
    assert tension(v, 'a', 'b') == aprox(240)
    s_fase = tension(v, 'xa', 'xn') * i(v, 'Ya').conjugate()
    assert s_fase.real == aprox(5000) and s_fase.real / abs(s_fase) == aprox(0.5)
    assert lineas(v) == aprox((r['b) Ia [A]'], r['b) Ib [A]'], r['b) Ic [A]']))


def test_12_33_y_12_34(spice, tmp_path):
    z = z_de_s(208, s_de(4800, 0.9) / 3)
    v = ac(spice, tmp_path, 'p1233', [*estrella(208), *lineas_y_carga_y(0, z)])
    r = s.problema_12_33()
    assert abs(i(v, 'La')) == aprox(r['IL [A]']) and abs(tension(v, 'a', 'b')) == aprox(r['VL [V]'])
    v = ac(spice, tmp_path, 'p1234', [*estrella(220 / R3), *lineas_y_carga_y(0, 10 - 16j)])
    r = s.problema_12_34()
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])
    assert potencia_ramas(v, ESTRELLA) == aprox(r['S [VA]'])


def test_12_35(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1235', [*estrella(230 / R3), *lineas_y_carga_y(0, 40 + 10j), *carga_delta(60 + 30j)])
    r = s.problema_12_35()
    st = potencia_ramas(v, DELTA + ESTRELLA)
    assert abs(i(v, 'La')) == aprox(r['a) IL [A]'])
    assert st == aprox(r['b) S [VA]'])
    assert st.real / abs(st) == aprox(r['c) fp'])


def test_12_36_fuente_reconstruida(spice, tmp_path):
    r = s.problema_12_36()
    zc = z_de_s(4200 / R3, s_de(1e6, 0.75) / 3)
    v = ac(spice, tmp_path, 'p1236', [*estrella(r['c) VL fuente [V]'] / R3), *lineas_y_carga_y(4 + 1j, zc)])
    assert abs(tension(v, 'xa', 'xb')) == aprox(4200)
    assert potencia_ramas(v, ESTRELLA) == aprox(r['a) S carga [VA]'])
    assert sum(abs(x) ** 2 * 4 for x in lineas(v)) == aprox(r['b) P línea [W]'])
    assert s_fuentes(v) == aprox(r['a) S fuente [VA]'])


def test_12_37(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1237', [*estrella(208 / R3), *lineas_y_carga_y(0, s.problema_12_37()['ZL [Ω]'])])
    st = potencia_ramas(v, ESTRELLA)
    assert st == aprox(12e3 - 16e3j)
    assert abs(i(v, 'La')) == aprox(s.problema_12_37()['IL [A]'])


def test_12_38(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1238', [*estrella(110), *lineas_y_carga_y(1 + 2j, 9 + 12j, neutro=1 + 2j)])
    assert potencia_ramas(v, ESTRELLA) == aprox(s.problema_12_38()['S carga [VA]'])
    assert abs(i(v, 'N')) < 1e-6


def circuito_12_39():
    return [*delta(100), *lineas_delta(5, nodos=('a', 'b', '0')), *carga_delta(8 - 6j, 10, 4 + 3j)]


def test_12_39_y_12_64(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1239', circuito_12_39())
    assert potencia_ramas(v, DELTA).real == aprox(s.problema_12_39()['P carga [W]'])
    r = s.problema_12_64()
    assert lineas(v) == aprox((r['IaA [A]'], r['IbB [A]'], r['IcC [A]']))
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))


def test_12_40(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1240', [*estrella(100), *lineas_delta(1 + 0.5j), *carga_delta(21 + 24j)])
    assert potencia_ramas(v, DELTA).real == aprox(s.problema_12_40()['P [W]'])


def test_12_41_y_12_42(spice, tmp_path):
    zd = z_de_s(400, s_de(5000 / 0.8, 0.8) / 3)
    v = ac(spice, tmp_path, 'p1241', [*estrella(400 / R3), *lineas_delta(0), *carga_delta(zd)])
    assert abs(i(v, 'La')) == aprox(s.problema_12_41()['IL [A]'])
    r = s.problema_12_42()
    v = ac(spice, tmp_path, 'p1242', [*estrella(r['VL [V]'] / R3), *lineas_y_carga_y(0, 30 - 40j)])
    assert potencia_ramas(v, ESTRELLA).real == aprox(7200)
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])


def test_12_44_fuente_reconstruida(spice, tmp_path):
    r = s.problema_12_44()
    zd = z_de_s(240, (12e3 + 5e3j) / 3)
    texto = [*estrella(r['VL fuente [V]'] / R3), *lineas_delta(1 + 3j), *carga_delta(zd)]
    v = ac(spice, tmp_path, 'p1244', texto)
    assert abs(tension(v, 'xa', 'xb')) == aprox(240)
    assert potencia_ramas(v, DELTA) == aprox(12e3 + 5e3j)
    sf = s_fuentes(v)
    assert sf.real / abs(sf) == aprox(r['fp fuente'])


def test_12_45_fuente_reconstruida(spice, tmp_path):
    r = s.problema_12_45()
    zy = z_de_s(440 / R3, s_de(450e3 / 0.708, 0.708) / 3)
    v = ac(spice, tmp_path, 'p1245', [*estrella(r['VL generador [V]'] / R3), *lineas_y_carga_y(0.5 + 2j, zy)])
    assert abs(tension(v, 'xa', 'xb')) == aprox(440)
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])
    assert potencia_ramas(v, ESTRELLA).real == aprox(450e3)


def test_12_46_y_12_49(spice, tmp_path):
    for nombre, vl, z, clave_y, clave_d, problema in (
        ('p1246', 110, 100, 'P estrella [W]', 'P delta [W]', s.problema_12_46),
        ('p1249', 220, 20 + 10j, 'b) P estrella [W]', 'a) P delta [W]', s.problema_12_49),
    ):
        r = problema()
        v = ac(spice, tmp_path, nombre + 'y', [*estrella(vl / R3), *lineas_y_carga_y(0, z)])
        assert potencia_ramas(v, ESTRELLA).real == aprox(r[clave_y])
        v = ac(spice, tmp_path, nombre + 'd', [*estrella(vl / R3), *lineas_delta(0), *carga_delta(z)])
        assert potencia_ramas(v, DELTA).real == aprox(r[clave_d])
    assert s.problema_12_46()['mayor'].startswith('delta')


def estrellas_extra(cargas, nodos=('xa', 'xb', 'xc')):
    """Estrellas adicionales [(nombre, z)] en paralelo con la de lineas_y_carga_y (mismo centro xn)."""
    return [
        linea
        for nombre, z in cargas
        for x, n in zip('abc', nodos, strict=True)
        for linea in impedancia(f'{nombre}{x}', n, 'xn', z)
    ]


def test_12_47(spice, tmp_path):
    vp = 13.8e3 / R3
    z1 = z_de_s(vp, s_de(250e3, 0.8) / 3)
    z2 = z_de_s(vp, s_de(300e3, 0.95, adelanto=True) / 3)
    z3 = z_de_s(vp, 450e3 / 3)
    v = ac(
        spice, tmp_path, 'p1247', [*estrella(vp), *lineas_y_carga_y(0, z1), *estrellas_extra([('E2', z2), ('E3', z3)])]
    )
    r = s.problema_12_47()
    sf = s_fuentes(v)
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])
    assert sf.real / abs(sf) == aprox(r['fp']) and sf.imag > 0
    assert sf == aprox(r['S [VA]'])


def test_12_48(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1248', [*estrella(240), *lineas_delta(2 + 3j), *carga_delta(40 + 15j, 60, 18 - 12j)])
    r = s.problema_12_48()
    assert lineas(v) == aprox((r['a) IaA [A]'], r['a) IbB [A]'], r['a) IcC [A]']))
    assert s_fuentes(v) == aprox(r['b) S fuente [VA]'])


def test_12_50(spice, tmp_path):
    vp = 240 / R3
    r = s.problema_12_50()
    texto = [*estrella(vp), *lineas_y_carga_y(0, z_de_s(vp, 1000)), *estrellas_extra([('E2', r['Z2 [Ω]'])])]
    v = ac(spice, tmp_path, 'p1250', texto)
    assert s_fuentes(v) == aprox(s_de(8000, 0.6))


# --- Sección 12.8: desbalanceados ---


def estrella_desbalanceada(za, zb, zc, neutro=None):
    """Líneas sin impedancia (La, Lb, Lc) y una estrella za, zb, zc a xn; con neutro, el amperímetro N de xn a 0."""
    texto = [*lineas_delta(0)]
    for x, z in zip('abc', (za, zb, zc), strict=True):
        texto += rama(f'Y{x}', f'x{x}', 'xn', z)
    if neutro is not None:
        texto += rama('N', 'xn', '0', neutro)
    return texto


def test_12_51(spice, tmp_path):
    texto = [*delta(*s.V_51), *lineas_delta(0, nodos=('a', 'b', '0')), *carga_delta(s.Z1_51, s.Z2_51, s.Z3_51)]
    v = ac(spice, tmp_path, 'p1251', texto)
    r = s.problema_12_51()
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['a) IAB [A]'], r['a) IBC [A]'], r['a) ICA [A]']))
    assert lineas(v) == aprox((r['b) IaA [A]'], r['b) IbB [A]'], r['b) IcC [A]']))
    assert tension(v, 'b', '0') / tension(v, 'a', 'b') == aprox(ang(1, 120))  # Vbc adelanta: secuencia acb


def test_12_52_y_12_54(spice, tmp_path):
    fuentes = estrella(ang(120, 120), 120, ang(120, -120))
    v = ac(spice, tmp_path, 'p1252', [*fuentes, *estrella_desbalanceada(ang(20, 60), 30, ang(40, 30), neutro=0)])
    r = s.problema_12_52()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert i(v, 'N') == aprox(r['In [A]'])
    v = ac(spice, tmp_path, 'p1254', [*estrella(210), *estrella_desbalanceada(*s.Z_54, neutro=0)])
    r = s.problema_12_54()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert s_fuentes(v) == aprox(r['S [VA]'])
    assert potencia_ramas(v, ESTRELLA) == aprox(r['S [VA]'])


@pytest.mark.parametrize(
    ('n', 'vp', 'z', 'claves'),
    [
        (53, 240, (100j, 60, 80), ('a) Ia [A]', 'a) Ib [A]', 'a) Ic [A]')),
        (57, 110, (80 + 50j, 20 + 30j, 60 - 40j), ('Ia [A]', 'Ib [A]', 'Ic [A]')),
    ],
)
def test_12_53_y_12_57_neutro_flotante(spice, tmp_path, n, vp, z, claves):
    v = ac(spice, tmp_path, f'p12{n}', [*estrella(vp), *estrella_desbalanceada(*z)])
    r = getattr(s, f'problema_12_{n}')()
    vnn = millman(terna(vp), z)
    assert v['xn'] == aprox(vnn) and r['VNn [V]'] == aprox(vnn)
    assert lineas(v) == aprox(tuple(r[k] for k in claves))
    if n == 53:
        st = potencia_ramas(v, ESTRELLA)
        assert st == aprox(r['b) S [VA]']) and st.real == aprox(r['b) P [W]'])


def test_12_53_con_100_ohm_resistivo():
    """Leída como resistor, las corrientes suman cero, dejan el mismo neutro en las tres fases y P = Σ|I|²R."""
    r = s.problema_12_53()
    corrientes = [r[f'con 100 Ω resistivo: a) I{x} [A]'] for x in 'abc']
    resistencias = (100, 60, 80)
    assert sum(corrientes) == aprox(0, abs=1e-9)
    neutros = [v - i * z for v, i, z in zip(terna(240), corrientes, resistencias, strict=True)]
    assert neutros[1] == aprox(neutros[0]) and neutros[2] == aprox(neutros[0])
    potencia = sum(abs(i) ** 2 * z for i, z in zip(corrientes, resistencias, strict=True))
    assert r['con 100 Ω resistivo: b) P [W]'] == aprox(potencia)


def test_12_55_y_12_56(spice, tmp_path):
    v = ac(
        spice, tmp_path, 'p1255', [*estrella(ang(240 / R3, -30)), *lineas_delta(0), *carga_delta(25j, ang(30, 30), 40)]
    )
    r = s.problema_12_55()
    assert tension(v, 'a', 'b') == aprox(240)
    assert (i(v, 'AB'), i(v, 'BC'), i(v, 'CA')) == aprox((r['IAB [A]'], r['IBC [A]'], r['ICA [A]']))
    assert potencia_ramas(v, DELTA) == aprox(r['S [VA]'])
    v = ac(spice, tmp_path, 'p1256', [*estrella(440), *lineas_delta(0), *carga_delta(10j, 20, -5j)])
    r = s.problema_12_56()
    assert lineas(v) == aprox((r['a) Ia [A]'], r['a) Ib [A]'], r['a) Ic [A]']))
    assert potencia_ramas(v, DELTA).real == aprox(r['b) P [W]'])
    assert s_fuentes(v) == aprox(r['c) S fuente [VA]'])


# --- Sección 12.9: PSpice ---


def test_12_59_a_60_hz(spice, tmp_path):
    texto = [*estrella(100), *lineas_delta(0), 'CA xa xn 0.2m', 'RB xb xn 40', 'LC xc xn 10m']
    v = ac(spice, tmp_path, 'p1259', texto, W60)
    r = s.problema_12_59()
    medidas = tuple(tension(v, f'x{x}', 'xn') for x in 'abc')
    assert medidas == aprox((r['VAN [V]'], r['VBN [V]'], r['VCN [V]']))
    z = (1 / (1j * W60 * 0.2e-3), 40, 1j * W60 * 10e-3)
    vnn = millman(terna(100), z)
    assert v['xn'] == aprox(vnn)


def test_12_60(spice, tmp_path):
    z1, z2, z3 = s.Z_60
    texto = [
        fuente('V1', 's1', '0', 220),
        fuente('V2', '0', 's2', 220),
        'R1 s1 x 4',
        'R2 0 m 4',
        'R3 s2 y 4',
        *impedancia('z1', 'x', 'm', z1),
        *impedancia('z2', 'm', 'y', z2),
        *rama('o', 'x', 'y', z3),
    ]
    v = ac(spice, tmp_path, 'p1260', texto)
    assert i(v, 'o') == aprox(s.problema_12_60()['Io [A]'])


def test_12_61(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1261', [*estrella(240), *lineas_y_carga_y(4 + 3j, 10 + 15j), *carga_delta(-36j)])
    r = s.problema_12_61()
    assert i(v, 'La') == aprox(r['IaA [A]'])
    assert tension(v, 'xb', 'xn') == aprox(r['VBN [V]'])


def circuito_12_62(zs):
    zl = 1 + 1j * W60 * 2e-3
    return [
        *delta(110, zs=zs),
        *lineas_delta(zl, W60, nodos=('a', 'b', '0')),
        'RA xa xn 16',
        'CB xb xn 133u',
        'LC xc xn 27m',
    ]


def test_12_62_corriente_dentro_de_la_fuente(spice, tmp_path):
    r = s.problema_12_62()
    v = ac(spice, tmp_path, 'p1262', circuito_12_62(1e-6), W60)
    assert i(v, 'Lb') == aprox(r['IbB [A]'])
    # Con 1 mΩ por fuente la corriente del lazo queda bien condicionada: es la que da la igualdad de las fuentes.
    v = ac(spice, tmp_path, 'p1262b', circuito_12_62(1e-3), W60)
    iab = v['vab#branch']  # de a hacia b por dentro de la fuente Vab
    assert iab == aprox((i(v, 'Lb') - i(v, 'La')) / 3)
    assert iab == aprox(r['Iab [A]'], rel=1e-3)


def test_12_63(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1263', [*estrella(220), *lineas_delta(2 + 1j), *carga_delta(40 + 20j, 50 - 30j, 25)])
    r = s.problema_12_63()
    assert i(v, 'La') == aprox(r['IaA [A]'])
    assert -i(v, 'CA') == aprox(r['IAC [A]'])


def test_12_65(spice, tmp_path):
    fuentes = delta(ang(240, 10), ang(240, -110), ang(240, 130), zs=0.2 + 1j)
    v = ac(
        spice, tmp_path, 'p1265', [*fuentes, *lineas_delta(0.6 + 0.5j, nodos=('a', 'b', '0')), *carga_delta(30 - 20j)]
    )
    r = s.problema_12_65()
    assert lineas(v) == aprox((r['IaA [A]'], r['IbB [A]'], r['IcC [A]']))


# --- Sección 12.10: aplicaciones ---


def test_12_66_tres_vatimetros(spice, tmp_path):
    texto = [*estrella(208 / R3), *estrella_desbalanceada(*s.R_66), *rama('N', '0', 'xn')]
    v = ac(spice, tmp_path, 'p1266', texto)
    r = s.problema_12_66()
    corrientes = lineas(v)
    assert corrientes == aprox((r['b) I1 [A]'], r['b) I2 [A]'], r['b) I3 [A]']))
    assert i(v, 'N') == aprox(r['b) In [A]'])
    w = [(tension(v, f'x{x}', 'xn') * c.conjugate()).real for x, c in zip('abc', corrientes, strict=True)]
    assert w == aprox([r['c) W1 [W]'], r['c) W2 [W]'], r['c) W3 [W]']])
    assert potencia_ramas(v, ESTRELLA).real == aprox(r['d) P [W]'])
    assert abs(tension(v, 'xa', 'xn')) == aprox(r['a) Vp [V]'])


def test_12_67(spice, tmp_path):
    zm = z_de_s(120, s_de(260e3, 0.85) / 3)
    texto = [*estrella(120), *lineas_delta(0), *rama('N', 'xn', '0')]
    for x, p in zip('abc', (24e3, 15e3, 9e3), strict=True):
        texto += [*impedancia(f'M{x}', f'x{x}', 'xm', zm), *impedancia(f'F{x}', f'x{x}', 'xn', 120**2 / p)]
    v = ac(spice, tmp_path, 'p1267', texto)
    r = s.problema_12_67()
    w = [(tension(v, f'x{x}') * c.conjugate()).real for x, c in zip('abc', lineas(v), strict=True)]
    assert w == aprox([r['a) Wa [W]'], r['a) Wb [W]'], r['a) Wc [W]']])
    assert i(v, 'N') == aprox(r['b) In [A]'])


def test_12_68(spice, tmp_path):
    r = s.problema_12_68()
    z = ang(r['d) Vp [V]'] / r['c) Ip [A]'], math.degrees(math.acos(r['b) fp'])))
    v = ac(spice, tmp_path, 'p1268', [*estrella(330 / R3), *lineas_y_carga_y(0, z)])
    st = potencia_ramas(v, ESTRELLA)
    assert st.real == aprox(4500) and abs(st) == aprox(r['a) |S| [VA]'])
    assert abs(i(v, 'La')) == aprox(8.4)


def test_12_69_con_y_sin_linea(spice, tmp_path):
    vp = 208 / R3
    cargas = [('E2', z_de_s(vp, s_de(12e3, 0.6) / 3)), ('E3', z_de_s(vp, 8e3 / 3))]
    z1 = z_de_s(vp, s_de(16e3, 0.85) / 3)
    v = ac(spice, tmp_path, 'p1269', [*estrella(vp), *lineas_y_carga_y(0, z1), *estrellas_extra(cargas)])
    r = s.problema_12_69()
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])
    assert s_fuentes(v) == aprox(r['S cargas [VA]'])
    vs = vp + i(v, 'La') * (0.4 - 0.8j)  # la fuente que mantiene 208 V en las cargas a través de la línea
    v = ac(spice, tmp_path, 'p1269l', [*estrella(vs), *lineas_y_carga_y(0.4 - 0.8j, z1), *estrellas_extra(cargas)])
    assert abs(tension(v, 'xa', 'xb')) == aprox(208)
    assert s_fuentes(v) == aprox(r['S fuente [VA]'])


def test_12_70_dos_vatimetros(spice, tmp_path):
    r = s.problema_12_70()
    v = ac(spice, tmp_path, 'p1270', [*estrella(240 / R3), *lineas_y_carga_y(0, r['Zp [Ω]'])])
    ia, _, ic = lineas(v)
    w1, w2 = (tension(v, 'a', 'b') * ia.conjugate()).real, (tension(v, 'c', 'b') * ic.conjugate()).real
    st = potencia_ramas(v, ESTRELLA)
    assert w2 / w1 == aprox(-400 / 1200)  # las lecturas guardan la proporción de los datos
    assert w1 + w2 == aprox(st.real) and R3 * (w2 - w1) == aprox(st.imag)
    assert r['P [W]'] == 800 and r['Q [var]'] / r['P [W]'] == aprox(st.imag / st.real)


def test_12_71_vatimetros_desbalanceada(spice, tmp_path):
    v = ac(
        spice,
        tmp_path,
        'p1271',
        [*estrella(ang(208 / R3, -30)), *lineas_delta(0), *carga_delta(20, 10 - 10j, 12 + 5j)],
    )
    r = s.problema_12_71()
    ia, _, ic = lineas(v)
    w1, w2 = (tension(v, 'a', 'b') * ia.conjugate()).real, (tension(v, 'c', 'b') * ic.conjugate()).real
    st = potencia_ramas(v, DELTA)
    assert (r['a) W1 [W]'], r['a) W2 [W]']) == aprox((w1, w2))
    assert w1 + w2 == aprox(st.real)
    assert r['b) |S| [VA]'] == aprox(abs(st))


def test_12_73_vatimetros(spice, tmp_path):
    z = 10 + 30j
    texto = [
        fuente('Vt', 't', '0', ang(240, -60)),
        fuente('Vb', 'b', '0', ang(240, -120)),
        *rama('Lt', 't', 'xt'),
        *rama('Lb', 'b', 'xb'),
        *rama('TM', 'xt', '0', z),
        *rama('MB', '0', 'xb', z),
        *rama('TB', 'xt', 'xb', z),
    ]
    v = ac(spice, tmp_path, 'p1273', texto)
    w1 = (tension(v, 'xt') * i(v, 'Lt').conjugate()).real
    w2 = (tension(v, 'xb') * i(v, 'Lb').conjugate()).real
    st = potencia_ramas(v, [('TM', 'xt', '0'), ('MB', '0', 'xb'), ('TB', 'xt', 'xb')])
    r = s.problema_12_73()
    assert (r['W1 [W]'], r['W2 [W]']) == aprox((w1, w2))
    assert w1 + w2 == aprox(st.real)
    assert R3 * abs(w1 - w2) == aprox(abs(st.imag))


def test_12_74_vatimetros(spice, tmp_path):
    z = 60 - 30j
    texto = [
        fuente('Vt', 't', '0', 208),
        fuente('Vb', 'b', '0', ang(208, -60)),
        *rama('Lt', 't', 'xt'),
        *rama('Lb', 'b', 'xb'),
        *rama('Yt', 'xt', 'xs', z),
        *rama('Ym', '0', 'xs', z),
        *rama('Yb', 'xb', 'xs', z),
    ]
    v = ac(spice, tmp_path, 'p1274', texto)
    w1 = (tension(v, 'xt') * i(v, 'Lt').conjugate()).real
    w2 = (tension(v, 'xb') * i(v, 'Lb').conjugate()).real
    st = potencia_ramas(v, [('Yt', 'xt', 'xs'), ('Ym', '0', 'xs'), ('Yb', 'xb', 'xs')])
    r = s.problema_12_74()
    assert (r['W1 [W]'], r['W2 [W]']) == aprox((w1, w2))
    assert w1 + w2 == aprox(st.real)
    assert R3 * abs(w1 - w2) == aprox(abs(st.imag))


def test_12_75_a_12_77_cuentas():
    r = s.problema_12_75()
    assert r['a) I [A]'] * 600 == aprox(12) and r['b) I [A]'] * 600 == aprox(120)
    p, rr = 1500.0, 0.3  # un aparato y un cableado cualesquiera
    assert (p / 120) ** 2 * rr / ((p / 240) ** 2 * rr) == aprox(s.problema_12_76()['pérdidas (120 V)/(240 V)'])
    r = s.problema_12_77()
    assert r['P generador [W]'] - r['pérdidas generador [W]'] == aprox(2500 + 3 * 80)


# --- Problemas de mayor extensión ---


def test_12_78_correccion(spice, tmp_path):
    vp = 440 / R3
    z = z_de_s(vp, (51e3 + 1j * math.sqrt(60e3**2 - 51e3**2)) / 3)
    c = s.problema_12_78()['C [F]']
    texto = [*estrella(vp), *lineas_y_carga_y(0, z, W60), *[f'Cc{x} x{x} xn {c!r}' for x in 'abc']]
    v = ac(spice, tmp_path, 'p1278', texto, W60)
    sf = s_fuentes(v)
    assert sf.real / abs(sf) == aprox(0.95) and sf.imag > 0


def test_12_79(spice, tmp_path):
    v = ac(spice, tmp_path, 'p1279', [*estrella(255), *lineas_y_carga_y(2, 12 + 5j)])
    r = s.problema_12_79()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert tension(v, 'xa', 'xn') == aprox(r['VAN [V]'])


def test_12_80(spice, tmp_path):
    vp = 208 / R3
    r = s.problema_12_80()
    cargas = [('E2', z_de_s(vp, r['S2 [VA]'] / 3)), ('E3', z_de_s(vp, s_de(8e3 / 0.7071, 0.7071, True) / 3))]
    texto = [*estrella(vp), *lineas_y_carga_y(0, z_de_s(vp, s_de(6e3, 0.83) / 3)), *estrellas_extra(cargas)]
    v = ac(spice, tmp_path, 'p1280', texto)
    sf = s_fuentes(v)
    assert abs(i(v, 'La')) == aprox(84.6) and sf.real / abs(sf) == aprox(0.8)


@pytest.mark.parametrize(('n', 'vl', 'zl'), [(81, 480, 0.02 + 0.05j), (82, 2400, 2 + 6j)])
def test_12_81_y_12_82_fuente_reconstruida(spice, tmp_path, n, vl, zl):
    vp = vl / R3
    r = getattr(s, f'problema_12_{n}')()
    if n == 81:
        potencias = [s_de(150e3, 0.8, True), 100e3, s_de(200e3, 0.6), 80e3 + 95e3j]
        cargas = [(f'E{k}', z_de_s(vp, x / 3)) for k, x in enumerate(potencias)]
        delta_extra = []
    else:
        cargas = [('E0', z_de_s(vp, s_de(400e3, 0.8) / 3))]
        delta_extra = carga_delta(10 + 8j)
    texto = [*estrella(r['VL fuente [V]'] / R3), *lineas_delta(zl), *estrellas_extra(cargas), *delta_extra]
    v = ac(spice, tmp_path, f'p12{n}', texto)
    assert abs(tension(v, 'xa', 'xb')) == aprox(vl)
    st = s_fuentes(v) - sum(abs(x) ** 2 * zl for x in lineas(v))
    assert st == aprox(r['S cargas [VA]'])


def test_12_83(spice, tmp_path):
    vp = 480 / R3
    p_motor = 120 * 746 / 0.95
    cargas = [('E0', z_de_s(vp, s_de(p_motor / 0.707, 0.707) / 3)), ('E1', z_de_s(vp, 80e3 / 3))]
    v = ac(spice, tmp_path, 'p1283', [*estrella(vp), *lineas_delta(0), *estrellas_extra(cargas)])
    r = s.problema_12_83()
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])
    assert s_fuentes(v) == aprox(r['S [VA]'])


def test_12_84(spice, tmp_path):
    vp = 440 / R3
    zm = z_de_s(440, s_de(4e3, 0.72) / 3)
    texto = [
        *estrella(vp),
        *lineas_delta(0),
        *carga_delta(zm),
        *impedancia('cap', 'xa', 'xb', -1j * 440**2 / 1800),
        *impedancia('luz', 'xc', 'xn', vp**2 / 800),
        *rama('N', 'xn', '0'),
    ]
    v = ac(spice, tmp_path, 'p1284', texto)
    r = s.problema_12_84()
    assert lineas(v) == aprox((r['Ia [A]'], r['Ib [A]'], r['Ic [A]']))
    assert -i(v, 'N') == aprox(r['In [A]'])  # la flecha de In apunta hacia las cargas


def test_12_85(spice, tmp_path):
    r = s.problema_12_85()
    v = ac(spice, tmp_path, 'p1285', [*estrella(240 / R3), *lineas_y_carga_y(0, r['R por fase [Ω]'])])
    assert potencia_ramas(v, ESTRELLA).real == aprox(27e3)
    assert abs(i(v, 'La')) == aprox(r['IL [A]'])


def test_12_86(spice, tmp_path):
    texto = [
        fuente('V1', 'a', '0', 120),
        fuente('V2', '0', 'b', 120),
        *rama('La', 'a', 'xa', 1),
        *rama('Lb', 'b', 'xb', 1),
        *rama('Ln', '0', 'xn', 1),
        *impedancia('A', 'xa', 'xn', 24 - 2j),
        *impedancia('B', 'xn', 'xb', 15 + 4j),
    ]
    v = ac(spice, tmp_path, 'p1286', texto)
    r = s.problema_12_86()
    assert (i(v, 'La'), i(v, 'Lb'), i(v, 'Ln')) == aprox((r['IaA [A]'], r['IbB [A]'], r['InN [A]']))


def test_12_87(spice, tmp_path):
    texto = [
        fuente('V1', 's1', '0', 115),
        fuente('V2', '0', 's2', 115),
        *rama('L1', 's1', 't', 1),
        *rama('Ln', '0', 'm', 2),
        *rama('L2', 's2', 'bb', 1),
        'Rtm t m 20',
        'Rmb m bb 30',
        'Rtb t q 15',
        'Ltb q bb 50m',
    ]
    v = ac(spice, tmp_path, 'p1287', texto, W60)
    r = s.problema_12_87()
    assert i(v, 'Ln') == aprox(r['In [A]'])
    assert tension(v, 's1') * entregada(v, 'V1').conjugate() == aprox(r['S1 [VA]'])
    assert tension(v, '0', 's2') * entregada(v, 'V2').conjugate() == aprox(r['S2 [VA]'])
