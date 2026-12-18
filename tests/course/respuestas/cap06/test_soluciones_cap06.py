"""Pruebas de las soluciones del capítulo 6: completitud y una comprobación independiente por problema.

Las formas de onda se comprueban con derivadas e integrales numéricas (diferencias centradas, scipy.integrate) de
los datos del problema, sin pasar por las fórmulas cerradas de la solución. Los circuitos se vuelven a escribir a
mano como netlists de ngspice y se simulan: en régimen transitorio (.tran con condiciones iniciales, dentro de un
bloque .control que mide los valores con meas), en cd (.op) o, para las capacitancias e inductancias equivalentes,
en ca a una sola frecuencia (.ac): la impedancia vista desde los terminales da C = 1/(ω|Z|) o L = |Z|/ω. Los
amplificadores operacionales ideales son fuentes de tensión controladas de ganancia 10⁶.
"""

import inspect
import math
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap06 as s
from scipy import integrate

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap06'


def derivada(f, t, h=1e-6):
    """Derivada numérica por diferencias centradas."""
    t = np.asarray(t, dtype=float)
    return (f(t + h) - f(t - h)) / (2 * h)


def integral(f, a, b, **opciones):
    """Integral numérica de f entre a y b."""
    return integrate.quad(f, a, b, limit=200, **opciones)[0]


def edo(derivadas, inicial, instantes):
    """Solución numérica de un sistema de ecuaciones diferenciales en los instantes dados."""
    solucion = integrate.solve_ivp(
        derivadas, (0.0, max(instantes)), inicial, t_eval=instantes, rtol=1e-10, atol=1e-12, method='LSODA'
    )
    return solucion.y


def transitorio(spice, tmp_path, nombre, lineas, paso, fin, medidas):
    """Corre un .tran (con uic) y mide {clave: (expresión, instante)} con meas; devuelve {clave: valor}.

    El fixture exige un análisis .op o .ac: se agrega un .op, que corre después del bloque propio e imprime las
    tensiones de nodo; por eso las medidas se llaman «med<clave>», para no confundirse con un nodo. La expresión se
    calcula antes con let (así se pueden medir diferencias como i(l1) − 4 sin perder cifras).
    """
    control = ['.control', 'set numdgt=10', f'tran {paso} {fin} 0 {paso} uic']
    for k, (expresion, t) in medidas.items():
        control += [f'let vec{k} = {expresion}', f'meas tran med{k} find vec{k} at={t}']
    control += ['print ' + ' '.join(f'med{k}' for k in medidas), '.endc']
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, *control, '.op', '.end', '']), encoding='utf-8')
    v = spice(ruta)
    return {k: v[f'med{k}'.lower()] for k in medidas}


def punto_de_operacion(spice, tmp_path, nombre, lineas):
    """Corre un .op y devuelve los valores de ngspice."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.op', '.end', '']), encoding='utf-8')
    return spice(ruta)


def impedancias(spice, tmp_path, nombre, redes, omega):
    """|Z| de cada red {clave: líneas} vista entre el nodo «t<clave>» y tierra, con .ac a la pulsación dada.

    Cada reactor lleva en serie 1 nΩ para que el punto de operación previo no tenga lazos de reactores.
    """
    lineas = ['.options rshunt=1e15']
    for clave, red in redes.items():
        lineas.append(f'I{clave} 0 t{clave} dc 0 ac 1')
        for linea in red:
            nombre_e, a, b, *resto = linea.split()
            if nombre_e[0].upper() == 'L':
                lineas += [f'{nombre_e} {a} s{nombre_e} {" ".join(resto)}', f'R{nombre_e} s{nombre_e} {b} 1n']
            else:
                lineas.append(linea)
    f = omega / (2 * math.pi)
    lineas.append(f'.ac lin 1 {f!r} {f!r}')
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.end', '']), encoding='utf-8')
    v = spice(ruta)
    return {clave: abs(v[f't{clave}'.lower()]) for clave in redes}


def capacitancias(spice, tmp_path, nombre, redes):
    """C equivalente (en las unidades de los valores de la netlist, con sufijo u) de cada red, con ω = 1 rad/s."""
    return {k: 1 / z * 1e6 for k, z in impedancias(spice, tmp_path, nombre, redes, 1.0).items()}


def inductancias(spice, tmp_path, nombre, redes, escala=1.0):
    """L equivalente de cada red con ω = 1000 rad/s, dividida por la escala (1e-3 para leer mH)."""
    return {k: z / 1000 / escala for k, z in impedancias(spice, tmp_path, nombre, redes, 1000.0).items()}


def aprox(x, rel=1e-3, abs=1e-12):
    """Tolerancia de las simulaciones de ngspice."""
    return pytest.approx(x, rel=rel, abs=abs)


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_6_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 87))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_6_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor)
        if isinstance(valor, float):
            assert math.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


def test_notas_de_diseno_nombran_netlists_que_existen():
    for n in (70, 71, 78, 79, 81, 82):
        nota = getattr(s, f'problema_6_{n}')()['nota']
        archivo = re.search(r'problema-6-\d+\.cir', nota).group(0)
        assert archivo == f'problema-6-{n}.cir' and (AQUI / archivo).is_file()


# --- Sección 6.2: capacitores ---


def test_6_1_derivada_y_potencia():
    t = np.linspace(0.05, 2, 17)
    assert s.corriente_6_1(t) == pytest.approx(5 * derivada(s.tension_6_1, t), rel=1e-7)
    assert s.potencia_6_1(t) == pytest.approx(s.tension_6_1(t) * s.corriente_6_1(t))


def test_6_2_energia_y_corriente():
    t = np.linspace(0, 0.02, 11)
    v = lambda t: 1000 * np.cos(377 * t)  # noqa: E731
    assert 0.5 * 20e-6 * v(t) ** 2 == pytest.approx(10 * np.cos(377 * t) ** 2)
    assert s.corriente_6_2(t) == pytest.approx(20e-6 * derivada(v, t, h=1e-8), rel=1e-5, abs=1e-9)


def test_6_3_6_4_6_7_6_9_integrales():
    assert s.problema_6_3()['i media [A]'] * 5 / 40e-3 == pytest.approx(220 - 160)
    for t in (0.1, 0.7, 2.0):
        assert float(s.tension_6_4(t)) == pytest.approx(1 + integral(lambda x: 6 * np.sin(4 * x), 0, t) / 2)
        assert float(s.tension_6_7(t)) == pytest.approx(10 + integral(lambda x: 4e-3 * x, 0, t) / 50e-3)
    r = s.problema_6_9()
    v2 = integral(lambda x: 6 * (1 - np.exp(-x)), 0, 2) / 0.5
    assert r['v(2 s) [V]'] == pytest.approx(v2)
    assert r['p(2 s) [W]'] == pytest.approx(v2 * 6 * (1 - np.exp(-2)))


def test_6_8_condiciones_iniciales():
    r = s.problema_6_8()
    a, b = r['a) A [V]'], r['a) B [V]']
    v = lambda t: a * np.exp(-100 * t) + b * np.exp(-600 * t)  # noqa: E731
    assert float(v(0.0)) == pytest.approx(50)
    assert float(4e-3 * derivada(v, 0.0, h=1e-8)) == pytest.approx(2.0, rel=1e-6)
    t = np.linspace(0, 0.02, 9)
    assert s.corriente_6_8(t) == pytest.approx(4e-3 * derivada(v, t, h=1e-8), rel=1e-6, abs=1e-9)
    assert r['b) w(0) [J]'] == pytest.approx(0.5 * 4e-3 * 50**2)


def test_6_12_potencia():
    t = np.linspace(0, 2e-3, 9)
    v = lambda t: 6 * np.exp(-2000 * t)  # noqa: E731
    i = 100e-3 * derivada(v, t, h=1e-9) + v(t) / 12
    assert s.potencia_6_12(t) == pytest.approx(v(t) * i, rel=1e-6)
    coeficiente = float(s.potencia_6_12(0.0))
    assert s.problema_6_12()['p(t) [W]'] == f'${coeficiente:.4g}e^{{-4000t}}$'


def test_6_5_6_6_6_10_formas_de_onda_spice(spice, tmp_path):
    for t, i in ((1e-3, 20e-3), (4e-3, -20e-3), (7e-3, 20e-3)):
        assert float(s.corriente_6_5(t)) == pytest.approx(i)
    v = transitorio(
        spice,
        tmp_path,
        'seccion_6_2_ms',
        [
            'V5 a5 0 PWL(0 0 2m 10 6m -10 8m 0)', 'C5 a5 0 4u',
            'V6 a6 0 PWL(0 0 2m 10 4m 10 8m -10 10m -10 12m 0)', 'C6 a6 0 30u',
        ],
        '1u',
        '12m',
        {
            **{f'i5x{k}': ('i(v5)', t) for k, t in enumerate((1e-3, 4e-3, 7e-3))},
            **{f'i6x{k}': ('i(v6)', t) for k, t in enumerate((1e-3, 3e-3, 6e-3, 9e-3, 11e-3))},
        },
    )  # fmt: skip
    for k, t in enumerate((1e-3, 4e-3, 7e-3)):
        assert -v[f'i5x{k}'] == aprox(float(s.corriente_6_5(t)))
    for k, t in enumerate((1e-3, 3e-3, 6e-3, 9e-3, 11e-3)):
        assert -v[f'i6x{k}'] == aprox(float(s.corriente_6_6(t)), abs=1e-6)
    v = transitorio(
        spice, tmp_path, 'problema_6_10', ['V10 a 0 PWL(0 0 1u 16 3u 16 4u 0)', 'C10 a 0 2m'], '1n', '4u',
        {f'i10x{k}': ('i(v10)', t) for k, t in enumerate((0.5e-6, 2e-6, 3.5e-6))},
    )  # fmt: skip
    for k, t in enumerate((0.5e-6, 2e-6, 3.5e-6)):
        assert -v[f'i10x{k}'] == aprox(float(s.corriente_6_10(t)), abs=1e-3)


def test_6_11_integral_spice(spice, tmp_path):
    instantes = (1.0, 2.0, 3.0, 4.0, 5.0, 7.0, 8.0, 9.0)
    for t in instantes:
        i = lambda x: float(s._por_tramos(x, s.T_6_11, s.I_6_11))  # noqa: E731
        assert float(s.tension_6_11(t)) == pytest.approx(10 + integral(i, 0, t, points=s.T_6_11) / 4e-3)
    v = transitorio(
        spice, tmp_path, 'problema_6_11',
        ['I11 0 c PWL(0 15m 2 15m 2.000001 -10m 4 -10m 4.000001 0 6 0 6.000001 10m 8 10m 8.000001 0)',
         'C11 c 0 4m ic=10'],
        '1m', '9', {f'v11x{k}': ('v(c)', t) for k, t in enumerate(instantes)},
    )  # fmt: skip
    for k, t in enumerate(instantes):
        assert v[f'v11x{k}'] == aprox(float(s.tension_6_11(t)))


def test_6_13_cd_spice(spice, tmp_path):
    v = punto_de_operacion(
        spice, tmp_path, 'problema_6_13',
        ['R1 n1 0 30', 'C1 n1 0 1u', 'R2 n1 n2 10', 'R3 n2 m 20', 'V1 m 0 60', 'R4 n2 n3 50', 'C2 n3 0 1u'],
    )  # fmt: skip
    r = s.problema_6_13()
    assert (v['n1'], v['n3']) == (aprox(r['v1 [V]']), aprox(r['v2 [V]']))


# --- Sección 6.3: capacitores en serie y en paralelo ---

REDES_C = {
    '14': ['C14a t14 m14 20u', 'C14b m14 0 60u', 'C14c t14 n14 30u', 'C14d n14 0 70u'],
    '16': ['C16a t16 0 14u', 'C16b t16 x16 20u', 'C16c x16 0 80u'],
    '17a': ['Ca1 t17a p17a 4u', 'Ca2 p17a 0 3u', 'Ca3 p17a 0 6u', 'Ca4 p17a x17a 12u', 'Ca5 x17a 0 4u'],
    '17b': ['Cb1 t17b 0 5u', 'Cb2 t17b q17b 6u', 'Cb3 q17b 0 4u', 'Cb4 q17b 0 2u'],
    '17c': ['Cc1 t17c p17c 2u', 'Cc2 p17c r17c 3u', 'Cc3 r17c q17c 6u', 'Cc4 p17c q17c 4u', 'Cc5 q17c 0 3u'],
    '18': ['C18a l18 r18 4u', 'C18b l18 r18 4u', 'C18c l18 t18 4u', 'C18d l18 p18 4u', 'C18e p18 t18 4u',
           'C18f r18 0 4u', 'C18g r18 q18 4u', 'C18h q18 0 4u'],
    '19': ['C19a t19 p19 12u', 'C19b p19 q19 80u', 'C19c p19 q19 40u', 'C19d p19 0 12u', 'C19e 0 q19 50u',
           'C19f q19 d19 30u', 'C19g q19 d19 20u', 'C19h q19 d19 10u', 'C19i 0 d19 60u'],
    '20': ['C20a t20 m20 1u', 'C20b t20 m20 1u', 'C20c m20 n20 2u', 'C20d m20 n20 2u', 'C20e m20 n20 2u',
           'C20f n20 0 3u', 'C20g n20 0 3u', 'C20h n20 0 3u', 'C20i n20 0 3u'],
    '21': ['C21a t21 a21 5u', 'C21b a21 0 2u', 'C21c a21 b21 6u', 'C21d b21 0 3u', 'C21e b21 c21 4u',
           'C21f c21 0 12u'],
    '22': ['C22a t22 0 40u', 'C22b t22 l22 10u', 'C22c t22 l22 35u', 'C22d t22 l22 15u', 'C22e l22 r22 20u',
           'C22f r22 0 10u', 'C22g r22 0 5u', 'C22h r22 0 15u'],
    '28': ['C28a t28 l28 40u', 'C28b l28 0 10u', 'C28c t28 r28 50u', 'C28d r28 0 20u', 'C28e l28 r28 30u'],
    '29a': ['C29a t29a x29a 1u', 'C29b t29a 0 1u', 'C29c 0 x29a 1u', 'C29d x29a y29a 1u', 'C29e y29a 0 1u'],
    '29b': ['C29f t29b w29b 1u', 'C29g t29b w29b 1u', 'C29h w29b 0 1u', 'C29i w29b 0 1u'],
    '33': ['C33a t33 0 5u', 'C33b t33 0 3u', 'C33c t33 0 2u'],
}  # fmt: skip


def test_6_14_a_6_33_capacitancias_spice(spice, tmp_path):
    c = capacitancias(spice, tmp_path, 'capacitancias', REDES_C)
    assert c['14'] == aprox(s.problema_6_14()['Ceq [pF]'])
    assert c['16'] == aprox(30.0)  # con el C hallado, la red vale lo pedido
    assert s.problema_6_16()['C [µF]'] == pytest.approx(20.0)
    r = s.problema_6_17()
    assert (c['17a'], c['17b'], c['17c']) == (aprox(r['a) Ceq [F]']), aprox(r['b) Ceq [F]']), aprox(r['c) Ceq [F]']))
    for n in (18, 19, 20, 21, 22, 28):
        assert c[str(n)] == aprox(getattr(s, f'problema_6_{n}')()['Ceq [µF]']), n
    r = s.problema_6_29()
    assert (c['29a'], c['29b']) == (aprox(r['a) Ceq/C']), aprox(r['b) Ceq/C']))
    assert c['33'] == aprox(s.problema_6_33()['CTh [F]'])


def test_6_28_otra_reduccion():
    """El puente se resuelve también con la transformación Δ-Y del triángulo T–L–R."""
    ctl, ctr, clr = 40.0, 50.0, 30.0
    # Para capacitores (admitancias), Y = suma de productos de a pares / capacitancia opuesta.
    suma = ctl * ctr + ctr * clr + clr * ctl
    ct, cl, cr = suma / clr, suma / ctr, suma / ctl
    ceq = s._serie_c(ct, s._paralelo_c(s._serie_c(cl, 10.0), s._serie_c(cr, 20.0)))
    assert s.problema_6_28()['Ceq [µF]'] == pytest.approx(ceq)


def test_6_23_a_6_25_divisores_spice(spice, tmp_path):
    v = transitorio(
        spice,
        tmp_path,
        'divisores_capacitivos',
        [
            'V23 t23 0 PWL(0 0 1m 120)', 'C23a t23 x23 4u', 'C23b x23 0 2u', 'C23c x23 y23 6u', 'C23d y23 0 3u',
            'V24 t24 0 PWL(0 0 1m 90)', 'C24a t24 0 30u', 'C24b t24 y24 60u', 'C24c y24 0 14u', 'C24d y24 z24 20u',
            'C24e z24 0 80u',
            'V25 t25 0 PWL(0 0 1m 10)', 'C25a t25 m25 1u', 'C25b m25 0 3u',
            'I25 0 p25 PWL(0 0 1m 1m)', 'V25a p25 q25 0', 'C25c q25 0 1u', 'V25b p25 r25 0', 'C25d r25 0 3u',
            'V25c t25 s25 0',
        ],
        '1u',
        '2m',
        {
            'vx23': ('v(x23)', 2e-3), 'vy23': ('v(y23)', 2e-3), 'vy24': ('v(y24)', 2e-3),
            'vz24': ('v(z24)', 2e-3), 'vm25': ('v(m25)', 2e-3), 'ia25': ('i(v25a)', 0.5e-3),
            'ib25': ('i(v25b)', 0.5e-3),
        },
    )  # fmt: skip
    r = s.problema_6_23()
    assert r['a) v 4 µF [V]'] == aprox(120 - v['vx23'])
    assert r['a) v 2 µF [V]'] == aprox(v['vx23'])
    assert r['a) v 6 µF [V]'] == aprox(v['vx23'] - v['vy23'])
    assert r['a) v 3 µF [V]'] == aprox(v['vy23'])
    assert r['b) w 3 µF [mJ]'] == aprox(0.5 * 3e-6 * v['vy23'] ** 2 * 1e3)
    r = s.problema_6_24()
    assert r['a) v 60 µF [V]'] == aprox(90 - v['vy24'])
    assert r['a) v 14 µF [V]'] == aprox(v['vy24'])
    assert r['a) v 20 µF [V]'] == aprox(v['vy24'] - v['vz24'])
    assert r['a) v 80 µF [V]'] == aprox(v['vz24'])
    assert r['b) w 20 µF [mJ]'] == aprox(0.5 * 20e-6 * (v['vy24'] - v['vz24']) ** 2 * 1e3)
    # 6.25 con C1 = 1 µF y C2 = 3 µF: v1 = 3/4 vs y v2 = 1/4 vs; i1 = 1/4 is e i2 = 3/4 is.
    assert (10 - v['vm25'], v['vm25']) == (aprox(7.5), aprox(2.5))
    total = v['ia25'] + v['ib25']
    assert (v['ia25'] / total, v['ib25'] / total) == (aprox(0.25), aprox(0.75))


def test_6_26_6_27_6_15():
    r = s.problema_6_26()
    cargas = [r[f'b) q {c} µF [mC]'] for c in (5, 10, 20)]
    assert r['c) w [J]'] == pytest.approx(sum(q * 1e-3 * 150 / 2 for q in cargas))

    # Todas las combinaciones serie-paralelo de cuatro capacitores de 4 µF, generadas por recursión.
    def combinaciones(n):
        if n == 1:
            return {4.0}
        salida = set()
        for k in range(1, n):
            for a in combinaciones(k):
                for b in combinaciones(n - k):
                    salida |= {round(a + b, 12), round(a * b / (a + b), 12)}
        return salida

    valores = combinaciones(4)
    r = s.problema_6_27()
    assert (r['mínimo [µF]'], r['máximo [µF]']) == (pytest.approx(min(valores)), pytest.approx(max(valores)))
    r = s.problema_6_15()
    # En serie: la suma de tensiones es 100 V con w = Cv²/2 en cada uno.
    v20, v30 = math.sqrt(2 * r['b) w 20 µF [mJ]'] * 1e-3 / 20e-6), math.sqrt(2 * r['b) w 30 µF [mJ]'] * 1e-3 / 30e-6)
    assert v20 + v30 == pytest.approx(100) and 20 * v20 == pytest.approx(30 * v30)


def test_6_30_6_31_spice(spice, tmp_path):
    for t in (0.5, 1.0, 1.5, 2.0, 2.5):
        esperado = integral(lambda x: float(s.corriente_6_30(x)), 0, t, points=[1.0, 2.0]) / 3e-6
        assert float(s.tension_6_30(t)) == pytest.approx(esperado)
    for t in (0.5, 2.0, 3.5, 4.5, 6.0):
        esperado = integral(lambda x: float(s.corriente_6_31(x)), 0, t, points=[1.0, 3.0, 5.0]) / 10e-6
        assert float(s.tension_6_31(t)) == pytest.approx(esperado)
    instantes30 = (0.5, 1.0, 1.5, 2.0, 3.0)
    instantes31 = (0.5, 2.0, 4.0, 6.0)
    v = transitorio(
        spice,
        tmp_path,
        'seccion_6_3_tran',
        [
            'I30 0 t30 PWL(0 0 1 60m 2 0)', 'C30a t30 m30 6u', 'C30b m30 0 3u',
            'I31 0 t31 PWL(0 0 1 20m 3 20m 3.000001 -20m 5 0)', 'V31a t31 a31 0', 'C31a a31 0 6u',
            'V31b t31 b31 0', 'C31b b31 0 4u',
        ],
        '1m',
        '6',
        {
            **{f'v30x{k}': ('v(m30)', t) for k, t in enumerate(instantes30)},
            **{f'v31x{k}': ('v(t31)', t) for k, t in enumerate(instantes31)},
            'i31a': ('i(v31a)', 4.0), 'i31b': ('i(v31b)', 4.0),
        },
    )  # fmt: skip
    for k, t in enumerate(instantes30):
        assert v[f'v30x{k}'] == aprox(float(s.tension_6_30(t)))
    for k, t in enumerate(instantes31):
        assert v[f'v31x{k}'] == aprox(float(s.tension_6_31(t)))
    # i1 = 6t − 30 mA e i2 = 4t − 20 mA en t = 4 s.
    assert (v['i31a'] * 1e3, v['i31b'] * 1e3) == (aprox(-6.0), aprox(-4.0))
    assert float(s.corriente_6_31(4.0)) * 1e3 == pytest.approx(-10.0)


def test_6_32_6_33_spice(spice, tmp_path):
    v = transitorio(
        spice,
        tmp_path,
        'problemas_6_32_y_6_33',
        [
            'I32 0 t32 EXP(30m 0 0 0.5 100 1)', 'C32a t32 x32 12u ic=50', 'C32b x32 0 20u ic=20',
            'C32c x32 0 40u ic=20',
            'V33 t33 0 PWL(0 0 1m 15)', 'C33a t33 a33 5', 'C33b a33 0 3', 'C33c a33 0 2',
        ],
        '0.1m',
        '1',
        {'t32': ('v(t32)', 0.5), 'x32': ('v(x32)', 0.5), 'a33': ('v(a33)', 0.5)},
    )  # fmt: skip
    v1, v2 = s.tension_6_32(0.5)
    assert (v['t32'] - v['x32'], v['x32']) == (aprox(float(v1)), aprox(float(v2)))
    r = s.problema_6_32()
    assert r['b) w 12 µF [J]'] == aprox(0.5 * 12e-6 * (v['t32'] - v['x32']) ** 2)
    assert r['b) w 40 µF [J]'] == aprox(0.5 * 40e-6 * v['x32'] ** 2)
    assert s.problema_6_33()['VTh [V]'] == aprox(v['a33'])


# --- Sección 6.4: inductores ---


def test_6_34_a_6_39_derivadas_e_integrales():
    i34 = lambda t: 6 * np.exp(-t / 2)  # noqa: E731
    r = s.problema_6_34()
    v = float(10e-3 * derivada(i34, 3.0))
    assert (r['v(3 s) [mV]'], r['p(3 s) [mW]']) == (pytest.approx(v * 1e3), pytest.approx(v * i34(3.0) * 1e3))
    assert s.problema_6_35()['L [mH]'] * 1e-3 * (0.05 / 2e-3) == pytest.approx(0.160)
    i36 = lambda t: 30 * t * np.exp(-2 * t)  # noqa: E731
    t = np.linspace(0, 2, 9)
    assert s.tension_6_36(t) == pytest.approx(12e-3 * derivada(i36, t), rel=1e-7, abs=1e-12)
    r = s.problema_6_36()
    assert r['b) p(1 s) [W]'] == pytest.approx(float(12e-3 * derivada(i36, 1.0)) * i36(1.0))
    assert r['c) w(1 s) [J]'] == pytest.approx(0.5 * 12e-3 * i36(1.0) ** 2)
    i37 = lambda t: 4 * np.sin(100 * t)  # noqa: E731
    t = np.linspace(0, np.pi / 200, 7)
    assert s.tension_6_37(t) == pytest.approx(12e-3 * derivada(i37, t, h=1e-8), rel=1e-6, abs=1e-9)
    assert s.problema_6_37()['w(π/200 s) [J]'] == pytest.approx(0.5 * 12e-3 * i37(np.pi / 200) ** 2)
    i38 = lambda t: np.where(t > 0, t * np.exp(-2 * t), 0.0)  # noqa: E731
    t = np.array([-1.0, -0.1, 0.1, 0.5, 1.0, 3.0])
    assert s.tension_6_38(t) == pytest.approx(40e-3 * derivada(i38, t), rel=1e-7, abs=1e-12)
    for t in (0.2, 1.0, 2.5):
        esperado = 1 + integral(lambda x: 3 * x**2 + 2 * x + 4, 0, t) / 0.2
        assert float(s.corriente_6_39(t)) == pytest.approx(esperado)
        esperado = 0.3 + integral(lambda x: 20 * (1 - np.exp(-2 * x)), 0, t) / 2
        assert float(s.corriente_6_41(t)) == pytest.approx(esperado)
    assert s.problema_6_41()['w(1 s) [J]'] == pytest.approx(0.5 * 2 * float(s.corriente_6_41(1.0)) ** 2)


def test_6_43_6_44_energias():
    assert s.problema_6_43()['w [mJ]'] == pytest.approx(integral(lambda i: 80e-3 * i, 0, 0.06) * 1e3)
    i = lambda t: 50e-3 * np.exp(-400 * t)  # noqa: E731
    t = np.linspace(0, 5e-3, 6)
    assert 0.1 * derivada(i, t, h=1e-9) == pytest.approx(-2 * np.exp(-400 * t), rel=1e-6)
    assert s.problema_6_44()['d) w(0) [µJ]'] == pytest.approx(0.5 * 0.1 * i(0.0) ** 2 * 1e6)


def test_6_40_6_42_6_45_6_85_spice(spice, tmp_path):
    for t in (0.5, 1.0, 1.5, 2.0, 3.0):
        esperado = integral(lambda x: float(s.tension_6_45(x)), 0, t, points=[1.0, 2.0]) / 10e-3
        assert float(s.corriente_6_45(t)) == pytest.approx(esperado, abs=1e-9)
    instantes42 = (0.5, 1.5, 2.5, 3.5, 4.5, 6.0)
    instantes45 = (0.5, 1.0, 1.5, 2.0, 3.0)
    v = transitorio(
        spice,
        tmp_path,
        'reactores_segundos',
        [
            'V42 t42 0 PWL(0 10 1 10 1.000001 0 2 0 2.000001 10 3 10 3.000001 0 4 0 4.000001 10 5 10 5.000001 0)',
            'L42 t42 0 5 ic=-1',
            'V45 t45 0 PWL(0 0 1 5 1.000001 -5 2 0)', 'L45 t45 0 10m ic=0',
        ],
        '1m',
        '6',
        {
            **{f'i42x{k}': ('i(l42)', t) for k, t in enumerate(instantes42)},
            **{f'i45x{k}': ('i(l45)', t) for k, t in enumerate(instantes45)},
        },
    )  # fmt: skip
    for k, t in enumerate(instantes42):
        assert v[f'i42x{k}'] == aprox(float(s.corriente_6_42(t)))
    for k, t in enumerate(instantes45):
        assert v[f'i45x{k}'] == aprox(float(s.corriente_6_45(t)), abs=1e-2)
    v = transitorio(
        spice,
        tmp_path,
        'reactores_ms',
        [
            'I40 0 a40 PWL(0 0 2m 10 4m 10 6m 0)', 'L40 a40 0 5m',
            'V85 t85 0 PWL(0 5 1m 5 1.000001m -5 2m -5 2.000001m 5 3m 5 3.000001m -5 4m -5)',
            'L85 t85 0 1.25m ic=0',
        ],
        '1u',
        '4m',
        {
            'v40a': ('v(a40)', 1e-3), 'v40b': ('v(a40)', 3e-3),
            'i85a': ('i(l85)', 1e-3), 'i85b': ('i(l85)', 2e-3), 'i85c': ('i(l85)', 3e-3),
        },
    )  # fmt: skip
    r = s.problema_6_40()
    assert (r['v(1 ms) [V]'], r['v(3 ms) [V]']) == (aprox(v['v40a']), aprox(v['v40b'], abs=1e-6))
    assert r['v(5 ms) [V]'] == pytest.approx(-r['v(1 ms) [V]'])
    assert (v['i85a'], v['i85b'], v['i85c']) == (aprox(4.0), aprox(0.0, abs=1e-4), aprox(4.0))


def test_6_46_a_6_48_y_6_64_cd_spice(spice, tmp_path):
    r47 = s.problema_6_47()['R [Ω]']
    v = punto_de_operacion(
        spice,
        tmp_path,
        'reactores_cd',
        [
            'I46 0 n46 3', 'R46a n46 0 4', 'R46b n46 x46 2', 'C46 x46 y46 2', 'R46c y46 0 5', 'L46 x46 0 0.5',
            'I47 0 n47 5', 'R47a n47 0 2', f'R47 n47 x47 {r47}', 'C47 n47 x47 160u', 'L47 x47 0 4m',
            'I48 0 a48 5m', 'R48a a48 0 30k', 'L48 a48 b48 2m', 'C48 b48 0 6u', 'R48b b48 0 20k',
            'I64 a64 0 6', 'R64 a64 0 5', 'L64 a64 0 0.5',
        ],
    )  # fmt: skip
    r = s.problema_6_46()
    assert r['vC [V]'] == aprox(v['x46'] - v['y46'], abs=1e-9)
    assert r['iL [A]'] == aprox(v['l46#branch'])
    assert r['wL [J]'] == aprox(0.5 * 0.5 * v['l46#branch'] ** 2)
    assert 0.5 * 160e-6 * (v['n47'] - v['x47']) ** 2 == aprox(0.5 * 4e-3 * v['l47#branch'] ** 2)
    r = s.problema_6_48()
    assert (r['i [mA]'], r['v [V]']) == (aprox(v['l48#branch'] * 1e3), aprox(v['b48']))
    assert s.problema_6_64()['a) i [A]'] == aprox(v['l64#branch'])


def test_6_64_conmutacion_spice(spice, tmp_path):
    v = transitorio(
        spice, tmp_path, 'problema_6_64', ['V64 s 0 12', 'R64 s b 4', 'L64 b 0 0.5 ic=-6'], '10u', '3',
        {'v0': ('v(b)', 1e-7), 'vf': ('v(b)', 3.0)},
    )  # fmt: skip
    r = s.problema_6_64()
    assert v['v0'] == aprox(r['b) v(0⁺) [V]'])
    assert v['vf'] == aprox(r['c) v(∞) [V]'], abs=1e-6)


# --- Sección 6.5: inductores en serie y en paralelo ---

REDES_L = {
    '49': ['L49a t49 m49 10m', 'L49b m49 0 10m', 'L49c m49 t49 10m', 'L49d t49 0 10m', 'L49e t49 0 10m'],
    '50': ['L50a t50 x50 16m', 'L50b x50 0 14m', 'L50c t50 y50 24m', 'L50d y50 0 36m'],
    '51': ['L51a t51 0 10m', 'L51b t51 p51 25m', 'L51c p51 0 60m', 'L51d p51 0 20m', 'L51e p51 0 30m'],
    '52': ['L52a t52 r52 10', 'L52b t52 m52 4', 'L52c m52 r52 6', 'L52d r52 s52 3', 'L52e s52 0 7', 'L52f t52 0 5'],
    '53': ['L53a t53 n1x53 6m', 'L53b n1x53 n2x53 8m', 'L53c n2x53 n3x53 12m', 'L53d n1x53 n3x53 5m',
           'L53e n3x53 n5x53 4m', 'L53f n3x53 n4x53 6m', 'L53g n1x53 n4x53 8m', 'L53h n4x53 n5x53 8m',
           'L53i n4x53 0 10m'],
    '54': ['L54a t54 p54 4', 'L54b p54 q54 10', 'R54w p54 q54 1u', 'L54c q54 0 6', 'L54d q54 0 12', 'L54e p54 u54 9',
           'L54f u54 0 3'],
    '55a': ['L55a t55a p55a 1m', 'L55b p55a x55a 1m', 'L55c x55a 0 1m', 'L55d p55a 0 1m', 'L55e p55a 0 1m'],
    '55b': ['L55f t55b f55b 1m', 'L55g t55b f55b 1m', 'L55h 0 f55b 1m', 'L55i 0 f55b 1m', 'L55j t55b 0 1m'],
    '56': ['L56a t56 0 1m', 'L56b t56 l56 1m', 'L56c t56 l56 1m', 'L56d t56 l56 1m', 'L56e l56 r56 1m',
           'L56f r56 0 1m', 'L56g r56 0 1m', 'L56h r56 0 1m'],
    '57': ['L57a t57 x57 4', 'L57b x57 0 3', 'E57 x57 y57 t57 x57 0.5', 'L57c y57 0 5'],
    '61': ['L61a t61 0 20m', 'L61b t61 y61 4m', 'L61c y61 0 6m'],
}  # fmt: skip


def test_6_49_a_6_57_inductancias_spice(spice, tmp_path):
    lm = inductancias(spice, tmp_path, 'inductancias', REDES_L)
    for n in (49, 50, 51, 53):
        assert lm[str(n)] * 1e3 == aprox(getattr(s, f'problema_6_{n}')()['Leq [mH]']), n
    for n in (52, 54, 57):
        assert lm[str(n)] == aprox(getattr(s, f'problema_6_{n}')()['Leq [H]']), n
    r = s.problema_6_55()
    assert (lm['55a'] * 1e3, lm['55b'] * 1e3) == (aprox(r['a) Leq/L']), aprox(r['b) Leq/L']))
    assert lm['56'] * 1e3 == aprox(s.problema_6_56()['Leq/L'])
    assert lm['61'] * 1e3 == aprox(s.problema_6_61()['a) Leq [mH]'])


def test_6_58_6_59_6_66_numericos():
    t = np.array([0.5, 1.5, 2.5, 3.5, 4.5, 5.5])
    assert s.tension_6_58(t) == pytest.approx(3 * derivada(s.corriente_6_58, t))
    t = np.linspace(0.1, 1, 5)
    assert 20e-3 * derivada(lambda t: 2 * np.exp(-50 * t), t, h=1e-8) == pytest.approx(-2 * np.exp(-50 * t))


def test_6_59_divisores_inductivos_spice(spice, tmp_path):
    v = transitorio(
        spice,
        tmp_path,
        'problema_6_59',
        ['V59 t 0 PWL(0 0 1m 1 2m 1)', 'L59a t m 1m', 'L59b m 0 3m',
         'I59 0 p PWL(0 0 1m 1)', 'V59a p q 0', 'L59c q 0 1m', 'V59b p r 0', 'L59d r 0 3m'],
        '1u', '2m', {'vm': ('v(m)', 0.5e-3), 'vt': ('v(t)', 0.5e-3), 'ia': ('i(v59a)', 1e-3), 'ib': ('i(v59b)', 1e-3)},
    )  # fmt: skip
    # a) v2 = L2/(L1 + L2) vs = 3/4 vs. b) i1 = L2/(L1 + L2) is = 3/4 is.
    assert v['vm'] / v['vt'] == aprox(0.75)
    assert v['ia'] / (v['ia'] + v['ib']) == aprox(0.75)


def test_6_60_a_6_62_y_6_65_spice(spice, tmp_path):
    instantes = (0.2, 0.5, 1.0, 2.0)
    medidas = {}
    for k, t in enumerate(instantes):
        medidas |= {f'i60x{k}': ('i(l60b)', t), f'i61ax{k}': ('i(l61a)', t), f'i61bx{k}': ('i(l61b)', t),
                    f'v61x{k}': ('v(t61)', t), f'i62ax{k}': ('i(l62b)', t), f'i62bx{k}': ('i(l62c)', t)}  # fmt: skip
    v = transitorio(
        spice,
        tmp_path,
        'reactores_en_paralelo',
        [
            'V60 t60 0 EXP(4 0 0 0.5 100 1)', 'L60a t60 0 3 ic=0', 'L60b t60 0 5 ic=2',
            'I61 0 t61 EXP(3m 0 0 1 100 1)', 'L61a t61 0 20m ic=1m', 'L61b t61 y61 4m ic=2m', 'L61c y61 0 6m ic=2m',
            'V62 p62 0 EXP(12m 0 0 0.3333333333333333 100 1)', 'L62a p62 x62 25m ic=-100m',
            'L62b x62 0 20m ic=-10m', 'L62c x62 0 60m ic=-90m',
        ],
        '20u',
        '2',
        medidas,
    )  # fmt: skip
    instantes65 = (2e-3, 5e-3, 20e-3, 0.1)
    medidas65 = {}
    for k, t in enumerate(instantes65):
        medidas65 |= {f'i65ax{k}': ('i(l65a)-4', t), f'i65bx{k}': ('i(l65b)+2', t)}
    v65 = transitorio(
        spice,
        tmp_path,
        'problema_6_65',
        ['V65 t65 0 EXP(50m 0 0 5m 100 1)', 'L65a 0 t65 5 ic=4', 'L65b 0 t65 20 ic=-2'],
        '0.5u',
        '0.1',
        medidas65,
    )
    for k, t in enumerate(instantes):
        assert v[f'i60x{k}'] == aprox(float(s.corriente_6_60(t)))
        assert v[f'i61ax{k}'] * 1e3 == aprox(math.exp(-t))
        assert v[f'i61bx{k}'] * 1e3 == aprox(2 * math.exp(-t))
        assert v[f'v61x{k}'] * 1e6 == aprox(-20 * math.exp(-t))
        i1, i2 = s.corrientes_6_62(t)
        assert (v[f'i62ax{k}'], v[f'i62bx{k}']) == (aprox(float(i1), abs=1e-6), aprox(float(i2), abs=1e-6))
    for k, t in enumerate(instantes65):
        i1, i2 = s.corrientes_6_65(t)
        assert v65[f'i65ax{k}'] == aprox(float(i1) - 4, abs=1e-9)
        assert v65[f'i65bx{k}'] == aprox(float(i2) + 2, abs=1e-9)
    r = s.problema_6_61()
    assert r['c) w 20 mH (1 s) [nJ]'] == pytest.approx(0.5 * 20e-3 * (1e-3 * math.exp(-1)) ** 2 * 1e9)
    assert s.problema_6_62()['a) i2(0) [mA]'] == pytest.approx(-90.0)


def test_6_65_balance_de_energia():
    r = s.problema_6_65()
    v = lambda t: 0.05 * np.exp(-200 * t)  # noqa: E731
    caja = integral(lambda t: v(t) * sum(s.corrientes_6_65(t)), 0, 1)
    assert r['b) w caja [mJ]'] == pytest.approx(caja * 1e3, rel=1e-9)
    i1, i2 = s.corrientes_6_65(1e3)
    final = 0.5 * 5 * float(i1) ** 2 + 0.5 * 20 * float(i2) ** 2
    assert r['a) w 5 H [J]'] + r['a) w 20 H [J]'] - final == pytest.approx(caja, rel=1e-6)


def test_6_65_textos_de_las_corrientes():
    """Cada texto «a ± b×10^{-n}e^{-200t}» da en t = 0 y en t → ∞ lo mismo que corrientes_6_65."""
    r = s.problema_6_65()
    patron = r'^\$(-?[\d.]+)([+-])([\d.]+)\\times 10\^\{(-\d+)\}e\^\{-200t\}\$$'
    al_inicio = [float(i) for i in s.corrientes_6_65(0.0)]
    al_final = [float(i) for i in s.corrientes_6_65(1e3)]
    esperados = {
        'c) i1(t) [A]': (al_inicio[0], al_final[0]),
        'c) i2(t) [A]': (al_inicio[1], al_final[1]),
        'd) i(t) [A]': (sum(al_inicio), sum(al_final)),
    }
    for clave, (inicial, final) in esperados.items():
        constante, signo, mantisa, exponente = re.match(patron, r[clave]).groups()
        coeficiente = float(f'{signo}{mantisa}e{exponente}')
        assert float(constante) + coeficiente == pytest.approx(inicial, abs=1e-12), clave
        assert float(constante) == pytest.approx(final, abs=1e-12), clave


def test_6_63_spice(spice, tmp_path):
    instantes = (1.0, 2.5, 3.5, 5.0)
    i1 = lambda t: s.corrientes_6_63(t)[0] + s.corrientes_6_63(t)[1]  # noqa: E731
    assert s.tension_6_63(np.array(instantes)) == pytest.approx(2 * derivada(i1, np.array(instantes)))
    v = transitorio(
        spice,
        tmp_path,
        'problema_6_63',
        # Gear: tras el salto de 2 s, el método trapezoidal de ngspice 47 deja en v = L di/dt una oscilación del 1 %.
        [
            'I63a 0 t PWL(0 0 3 3 6 0)',
            'I63b 0 t PWL(0 0 2 4 2.000001 0 4 0 4.000001 4 6 0)',
            'L63 t 0 2 ic=0',
            '.options method=gear',
        ],
        '1m',
        '6',
        {f'v63x{k}': ('v(t)', t) for k, t in enumerate(instantes)},
    )
    for k, t in enumerate(instantes):
        assert v[f'v63x{k}'] == aprox(float(s.tension_6_63(t)))


# --- Sección 6.6: aplicaciones ---


def test_6_67_a_6_77_amplificadores_spice(spice, tmp_path):
    v = transitorio(
        spice,
        tmp_path,
        'integradores_ms',
        [
            'V69 i69 0 PWL(0 20m 1m 20m 1.000001m 10m 2m 10m 2.000001m -20m 4m -20m 4.000001m -10m 5m -10m '
            '5.000001m 20m 6m 20m 6.000001m 0)',
            'R69 i69 n69 4meg', 'C69 n69 o69 1u ic=0', 'E69 o69 0 0 n69 1e6',
            'V72 s72 0 1', 'R72a s72 n72 10k', 'C72a n72 x72 2u ic=0', 'E72a x72 0 0 n72 1e6',
            'R72b x72 m72 20k', 'C72b m72 o72 0.5u ic=0', 'E72b o72 0 0 m72 1e6',
            'V76 i76 0 PWL(0 0 5m 0.1 15m 0)', 'C76 i76 n76 10u', 'R76 n76 o76 50k', 'E76 o76 0 0 n76 1e6',
        ],
        '1u',
        '15m',
        {
            **{f'v69x{k}': ('v(o69)', t) for k, t in enumerate(s.T_6_69[1:])},
            'v72': ('v(o72)', 1.5e-3), 'v76a': ('v(o76)', 2.5e-3), 'v76b': ('v(o76)', 10e-3),
        },
    )  # fmt: skip
    for k, t in enumerate(s.T_6_69[1:]):
        assert v[f'v69x{k}'] == aprox(float(s.tension_6_69(t)), abs=1e-9)
    assert v['v72'] * 1e3 == aprox(s.problema_6_72()['vo(1.5 ms) [mV]'])
    assert (v['v76a'], v['v76b']) == (aprox(-10.0), aprox(5.0))
    v = transitorio(
        spice,
        tmp_path,
        'amplificadores_s',
        [
            'V67 i67 0 SIN(0 10m 7.957747154594767 0 0)', 'R67 i67 n67 50k', 'C67 n67 o67 0.04u ic=0',
            'E67 o67 0 0 n67 1e6',
            'V68 i68 0 10', 'R68 i68 n68 50k', 'C68 n68 o68 100u ic=0', 'E68 o68 0 0 n68 1e6',
            'V73 i73 0 1', 'R73a 0 n73 100k', 'R73b n73 o73 100k', 'R73c i73 p73 100k', 'R73d o73 p73 100k',
            'C73 p73 0 1u ic=0', 'E73 o73 0 p73 n73 1e6',
            'V74 i74 0 PWL(0 0 1 10 3 -10 4 0)', 'C74 i74 n74 0.01u', 'R74 n74 o74 20k', 'E74 o74 0 0 n74 1e6',
            'V75 i75 0 PWL(0 0 10 0.12)', 'C75 i75 n75 10u', 'R75 n75 o75 250k', 'E75 o75 0 0 n75 1e6',
            'V77 i77 0 PWL(0 -4 1 -8 1.000001 0 3 8 3.000001 0 4 -4)', 'R77i i77 n77 1meg', 'R77f n77 o77 1meg',
            'C77 n77 o77 1u ic=0', 'E77 o77 0 0 n77 1e6',
        ],
        '0.5m',
        '7',
        {
            'v67a': ('v(o67)', 0.03), 'v67b': ('v(o67)', 0.1), 'v68': ('v(o68)', 6.0), 'v73': ('v(o73)', 0.05),
            'v74a': ('v(o74)', 0.5), 'v74b': ('v(o74)', 2.0), 'v74c': ('v(o74)', 3.5), 'v75': ('v(o75)', 5.0),
            **{f'v77x{k}': ('v(o77)', t) for k, t in enumerate((0.5, 1.0, 2.0, 3.0, 3.5, 4.0))},
        },
    )  # fmt: skip
    assert (v['v67a'], v['v67b']) == (aprox(float(s.tension_6_67(0.03))), aprox(float(s.tension_6_67(0.1))))
    assert v['v68'] == aprox(-12.0)
    assert s.problema_6_68()['t saturación [s]'] == pytest.approx(6.0)
    assert v['v73'] == aprox(2 / (100e3 * 1e-6) * 0.05)
    assert [v['v74a'] * 1e3, v['v74b'] * 1e3, v['v74c'] * 1e3] == [aprox(-2.0), aprox(2.0), aprox(-2.0)]
    assert v['v75'] * 1e3 == aprox(s.problema_6_75()['vo [mV]'])
    for k, t in enumerate((0.5, 1.0, 2.0, 3.0, 3.5, 4.0)):
        assert v[f'v77x{k}'] == aprox(float(s.tension_6_77(t)), abs=1e-4)


def test_6_77_ecuacion_de_la_entrada():
    t = np.array([0.3, 0.7, 1.5, 2.5, 3.4, 3.8])
    assert s.entrada_6_77(t) == pytest.approx(-s.tension_6_77(t) - derivada(s.tension_6_77, t))


def test_6_70_6_71_6_82_netlists(spice):
    v = spice(AQUI / 'problema-6-70.cir')
    assert (v['vo1'], v['vo2']) == (aprox(-5.0), aprox(-10.0))
    r = s.problema_6_70()
    assert r['R [kΩ]'] <= 100 and 1 / (r['R [kΩ]'] * 1e3 * r['C [µF]'] * 1e-6) == pytest.approx(50)
    v = spice(AQUI / 'problema-6-71.cir')
    assert (v['vo1'], v['vo2']) == (aprox(-0.5), aprox(-1.0))
    v = spice(AQUI / 'problema-6-82.cir')
    for k, t in enumerate((0.5, 1.0, 2.5, 4.0), start=1):
        esperado = 10 * math.sin(2 * t) + 2 * integral(lambda x: math.sin(2 * x), 0, t)
        assert v[f'vo{k}'] == aprox(esperado, abs=1e-4)


def test_6_78_6_79_6_81_computadoras_analogicas(spice):
    instantes = [1.0, 2.0, 5.0, 10.0]
    y = edo(lambda t, y: [y[1], 10 * np.sin(2 * t) - 2 * y[1] - y[0]], [2.0, 0.0], instantes)[0]
    v = spice(AQUI / 'problema-6-78.cir')
    assert [v['v1'], v['v2'], v['v5'], v['v10']] == [aprox(x, abs=1e-4) for x in y]
    instantes = [0.25, 0.5, 1.0, 2.0]
    y = edo(lambda t, y: [2 + np.sin(3 * t) - 4 * y[0]], [1.0], instantes)[0]
    v = spice(AQUI / 'problema-6-79.cir')
    assert [v['y1'], v['y2'], v['y3'], v['y4']] == [aprox(x, abs=1e-4) for x in y]
    instantes = [1.0, 2.0, 4.0, 6.0]
    y = edo(lambda t, y: [y[1], -2 * (1 + 0.5 * np.sin(t)) - 5 * y[0]], [0.0, 0.0], instantes)[0]
    v = spice(AQUI / 'problema-6-81.cir')
    assert [v['v1'], v['v2'], v['v4'], v['v6']] == [aprox(x, abs=1e-4) for x in y]


def test_6_80_ecuacion_spice(spice, tmp_path):
    instantes = (1.0, 3.0, 6.0)
    v = transitorio(
        spice,
        tmp_path,
        'problema_6_80',
        [
            'Vf m 0 SIN(-1 -0.5 0.1591549430918953 0 0)', 'Rff m ns 1meg', 'Rs1 o ns 500k', 'Rs2 x3 ns 200k',
            'Rsf ns z 1meg', 'Es z 0 0 ns 1e6',
            'R1 z n1 1meg', 'C1 n1 x1 1u ic=0', 'E1 x1 0 0 n1 1e6',
            'R2 x1 n2 1meg', 'C2 n2 o 1u ic=0', 'E2 o 0 0 n2 1e6',
            'R3 x1 n3 100k', 'R4 n3 x3 100k', 'E3 x3 0 0 n3 1e6',
        ],
        '1m',
        '6',
        {f'v80x{k}': ('v(o)', t) for k, t in enumerate(instantes)},
    )  # fmt: skip
    # La ecuación de la respuesta: vo'' + 5vo' + 2vo = f, con f = 1 + 0.5 sen t.
    y = edo(lambda t, y: [y[1], 1 + 0.5 * np.sin(t) - 5 * y[1] - 2 * y[0]], [0.0, 0.0], list(instantes))[0]
    assert [v[f'v80x{k}'] for k in range(3)] == [aprox(x, abs=1e-4) for x in y]


# --- Problemas de mayor extensión ---


def test_6_83_banco_de_capacitores():
    r = s.problema_6_83()
    ramas, por_rama = 8, 2
    assert r['capacitores'] == ramas * por_rama
    assert ramas * s._serie_c(*[10.0] * por_rama) == pytest.approx(40.0)
    assert 600 / por_rama <= 300  # la serie reparte 600 V en partes iguales


def test_6_84_6_86_derivadas():
    i = lambda t: 5e-3 * np.sin(np.pi * t) ** 2  # noqa: E731
    v = 8e-3 * derivada(i, 0.5)
    r = s.problema_6_84()
    assert r['p(0.5 s) [W]'] == pytest.approx(float(v * i(0.5)), abs=1e-15)
    assert r['w(0.5 s) [nJ]'] == pytest.approx(0.5 * 8e-3 * i(0.5) ** 2 * 1e9)
    t = np.linspace(0, 1, 7)
    p = 8e-3 * derivada(i, t) * i(t)
    assert 0.2 * np.pi * np.sin(2 * np.pi * t) * np.sin(np.pi * t) ** 2 * 1e-6 == pytest.approx(p, abs=1e-15)
    i86 = lambda t: 2 * t * np.exp(-10 * t)  # noqa: E731
    t = np.linspace(0, 0.5, 6)
    assert s.tension_6_86(t) == pytest.approx(12 * i86(t) + 0.2 * derivada(i86, t), rel=1e-7)
