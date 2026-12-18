"""Pruebas de las soluciones del capítulo 5: completitud y una comprobación independiente por problema.

Las soluciones usan el análisis nodal de _nodal con la restricción v_p = v_n del amplificador ideal. Las pruebas
vuelven a transcribir cada figura como netlist de ngspice, donde el amplificador ideal es una fuente de tensión
controlada por tensión de ganancia 10⁶ (E salida 0 p n 1e6) y el no ideal es Ri entre las entradas más A·vd detrás
de Ro; las corrientes de salida se miden con fuentes de 0 V. Las respuestas en letras se comparan, con valores de
muestra, con la función numérica que expone el módulo; los diseños se simulan y se compara la salida con la
especificación. Las netlists se agrupan por sección para correr pocas simulaciones: cada problema lleva su clave en
los nombres de nodos y elementos (prefijar). Los problemas que piden PSpice tienen su netlist en un archivo .cir.
"""

import inspect
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap05 as s

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap05'
IDEAL = 1e-4  # tolerancia relativa frente a la ganancia 10⁶ de la netlist


def prefijar(num, lineas):
    """Líneas de netlist de un problema con su clave en los nombres: nodo x → p{num}x, elemento Ra → R{num}xa."""
    salida = []
    for linea in lineas:
        nombre, *resto = linea.split()
        cantidad = 4 if nombre[0].upper() in 'EG' else 2
        nodos = ['0' if n == '0' else f'p{num}{n}' for n in resto[:cantidad]]
        salida.append(' '.join([f'{nombre[0]}{num}x{nombre[1:]}', *nodos, *resto[cantidad:]]))
    return salida


def correr(spice, tmp_path, nombre, circuitos):
    """Corre en ngspice los circuitos {clave: líneas} juntos (análisis .op) y devuelve una función de consulta.

    La función devuelve, para (clave, 'x'), la tensión del nodo x y, para (clave, 'i', 'Va'), la corriente de la
    fuente Va (de su borne + a su borne − por dentro de la fuente).
    """
    lineas = [linea for num, c in circuitos.items() for linea in prefijar(num, c)]
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.op', '.end', '']), encoding='utf-8')
    v = spice(ruta)

    def consulta(num, nodo, fuente=None):
        if nodo == 'i':
            return v[f'{fuente[0]}{num}x{fuente[1:]}#branch'.lower()]
        return 0.0 if nodo == '0' else v[f'p{num}{nodo}'.lower()]

    return consulta


def aprox(x, rel=IDEAL):
    return pytest.approx(x, rel=rel, abs=1e-9)


def exacto(x):
    return pytest.approx(x, rel=1e-6, abs=1e-12)


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_5_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 94))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_5_{n}')()
    assert resultado['metodo']
    assert [k for k in resultado if k not in ('metodo', 'nota')]
    for clave, valor in resultado.items():
        assert '$' not in clave and '|' not in str(valor)
        if isinstance(valor, float):
            assert np.isfinite(valor)
        if isinstance(valor, str):
            assert valor.count('$') % 2 == 0, (n, clave)
    for texto in (resultado['metodo'], resultado.get('nota', '')):
        assert '*' not in texto and '_' not in texto and '$' not in texto


def test_nodal_con_amplificador_ideal_cumple_lck():
    # Inversor con carga: la corriente que entrega el amplificador es la suma de las de sus dos resistores.
    v = s._nodal([('V', 's', '0', 1.0), ('R', 's', 'n', 1e3), ('R', 'n', 'o', 3e3), ('R', 'o', '0', 2e3),
                  ('OA', '0', 'n', 'o')])  # fmt: skip
    assert v['n'] == pytest.approx(0.0, abs=1e-15) and v['o'] == pytest.approx(-3.0)
    assert v['i(o)'] == pytest.approx(v['o'] / 2e3 + (v['o'] - v['n']) / 3e3)


# --- Sección 5.2: amplificadores operacionales ---

CIRCUITOS_5_2 = {
    5: ['Vs p 0 1', 'Ri p o 10k', 'Ea x 0 p o 1e5', 'Ro x o 100'],
    6: ['Vs n o 1m', 'Ri 0 n 2meg', 'Ea x 0 0 n 2e5', 'Ro x o 50'],
    7: ['Vs s 0 1m', 'Ra s n 10k', 'Rb n o 100k', 'Ri 0 n 100k', 'Ea x 0 0 n 1e5', 'Ro x o 100'],
}


def test_5_1_a_5_4():
    r = s.problema_5_1()
    assert 10 ** (r['c) A [dB]'] / 20) == pytest.approx(8e4)
    assert s.problema_5_2()['vo [V]'] == pytest.approx(1.0)
    assert s.problema_5_3()['vo [V]'] == pytest.approx(10.0)
    v1 = s.problema_5_4()['v1 [mV]'] * 1e-3
    assert 2e6 * (1e-3 - v1) == pytest.approx(-4.0)


def test_5_5_a_5_7_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_2', CIRCUITOS_5_2)
    assert s.problema_5_5()['vo/vi'] == exacto(v(5, 'o'))
    assert s.problema_5_6()['vo [mV]'] == exacto(v(6, 'o') * 1e3)
    r = s.problema_5_7()
    assert (r['vd [µV]'], r['vo [mV]']) == (exacto(v(7, 'n') * 1e6), exacto(v(7, 'o') * 1e3))


# --- Sección 5.3: amplificador operacional ideal ---

CIRCUITOS_5_3 = {
    '8a': ['Ia 0 n 1m', 'Ra n o 2k', 'Ea o 0 0 n 1e6'],
    '8b': ['Vp p 0 1', 'Vb n t 2', 'Ra t o 10k', 'Rb o 0 2k', 'Ea o 0 p n 1e6'],
    '9a': ['Ia 0 n 1m', 'Ra n o 2k', 'Vp p 0 4', 'Ea o 0 p n 1e6'],
    '9b': ['Vp p 0 3', 'Vb n o 1', 'Ra o 0 2k', 'Ea o 0 p n 1e6'],
    10: ['Vs s 0 1', 'Ra s p 20k', 'Rb o n 10k', 'Rc n 0 10k', 'Ea o 0 p n 1e6'],
    11: ['Vs s 0 3', 'Ra s n 2k', 'Rb s p 5k', 'Rc p 0 10k', 'Rd n o 8k', 'Re o 0 4k', 'Ea y 0 p n 1e6',
         'Vio y o 0'],
    12: ['Vs s 0 1', 'Ra s n 5k', 'Rb n o 25k', 'Rc p 0 10k', 'Ea o 0 p n 1e6'],
    13: ['Vs s 0 1', 'Ra s p 10k', 'Rb p 0 90k', 'Rc n 0 50k', 'Rd n o 100k', 'Re o 0 10k', 'Ea y 0 p n 1e6',
         'Vio y o 0'],
    14: ['Ia 0 a 2m', 'Ra a 0 5k', 'Rb a n 20k', 'Rc a o 10k', 'Rd o n 10k', 'Ea o 0 0 n 1e6'],
}  # fmt: skip


def test_5_8_a_5_14_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_3', CIRCUITOS_5_3)
    for n in (8, 9):
        r = getattr(s, f'problema_5_{n}')()
        assert (r['a) vo [V]'], r['b) vo [V]']) == (aprox(v(f'{n}a', 'o')), aprox(v(f'{n}b', 'o')))
    assert s.problema_5_10()['vo/vs'] == aprox(v(10, 'o'))
    for n in (11, 13):
        r = getattr(s, f'problema_5_{n}')()
        assert (r['vo [V]'], r['io [mA]']) == (aprox(v(n, 'o')), aprox(v(n, 'i', 'Vio') * 1e3))
    assert s.problema_5_12()['vo/vs'] == aprox(v(12, 'o'))
    assert s.problema_5_14()['vo [V]'] == aprox(v(14, 'o'))


# --- Sección 5.4: amplificador inversor ---

CIRCUITOS_5_4 = {
    15: ['Ia 0 n 1m', 'R1 n t 20k', 'R2 t 0 25k', 'R3 t o 40k', 'Ea o 0 0 n 1e6'],
    16: ['Vs s 0 0.5', 'Vx s m 0', 'Ra m n 5k', 'Rb n o 10k', 'Rc o p 2k', 'Rd p 0 8k', 'Ea y 0 p n 1e6',
         'Vio y o 0'],
    '17a': ['Vs s 0 1', 'Ra s n 5k', 'Rb n o 12k', 'Rc o 0 10k', 'Ea o 0 0 n 1e6'],
    '17b': ['Vs s 0 1', 'Ra s n 5k', 'Rb n o 80k', 'Rc o 0 10k', 'Ea o 0 0 n 1e6'],
    '17c': ['Vs s 0 1', 'Ra s n 5k', 'Rb n o 2meg', 'Rc o 0 10k', 'Ea o 0 0 n 1e6'],
    '18v': ['Vs s 0 2m', 'Ra s n 2k', 'Rb n o 10k', 'Rc o 0 8k', 'Ea o 0 0 n 1e6', 'Rd o a 12k'],
    '18i': ['Vs s 0 2m', 'Ra s n 2k', 'Rb n o 10k', 'Rc o 0 8k', 'Ea o 0 0 n 1e6', 'Rd o a 12k', 'Vc a 0 0'],
    '18c': ['Vs s 0 2m', 'Ra s n 2k', 'Rb n o 10k', 'Rc o 0 8k', 'Ea o 0 0 n 1e6', 'Rd o a 12k', 'Re a 0 20k'],
    19: ['Vs s 0 1', 'Ra s a 2k', 'Rb a 0 4k', 'Rc a n 4k', 'Rd n o 10k', 'Re o 0 5k', 'Ea y 0 0 n 1e6',
         'Vio y o 0'],
    20: ['Vs s 0 9', 'Ra s a 4k', 'Rb a n 4k', 'Rc a o 8k', 'Rd o n 2k', 'Ea o 0 0 n 1e6'],
    21: ['Vs s 0 3', 'Ra s n 4k', 'Rb n o 10k', 'Vp p 0 1', 'Ea o 0 p n 1e6'],
    22: ['Vs s 0 1', 'Ra s n 10k', 'Rb n o 150k', 'Ea o 0 0 n 1e6'],
    23: ['Vs s 0 1', 'R1 s n 3k', 'R2 n 0 7k', 'Rf n o 12k', 'Ea o 0 0 n 1e6'],
    24: ['Vs r 0 1', 'R1 0 t 1k', 'R2 t r 2k', 'R3 0 b 3k', 'R4 b r 4k', 'Rf t o 5k', 'Ea o 0 b t 1e6'],
}  # fmt: skip


def test_5_15_a_5_24_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_4', CIRCUITOS_5_4)
    vo_is = v(15, 'o') / 1e-3
    assert s.problema_5_15()['b) vo/is [kΩ]'] == aprox(vo_is * 1e-3)
    assert s.ganancia_5_15(20e3, 25e3, 40e3) == aprox(vo_is)
    r = s.problema_5_16()
    assert (r['ix [µA]'], r['iy [µA]']) == (aprox(v(16, 'i', 'Vx') * 1e6), aprox(v(16, 'i', 'Vio') * 1e6))
    r = s.problema_5_17()
    # Con ganancia de lazo cerrado 400 la netlist (A = 10⁶) se aparta del ideal en 4×10⁻⁴.
    assert [r[f'{k}) vo/vi'] for k in 'abc'] == aprox([v(f'17{k}', 'o') for k in 'abc'], rel=1e-3)
    r = s.problema_5_18()
    vth, isc = v('18v', 'a'), v('18i', 'i', 'Vc')
    assert (r['VTh [mV]'], r['RTh [kΩ]']) == (aprox(vth * 1e3), aprox(vth / isc * 1e-3))
    assert r['p [nW]'] == aprox(v('18c', 'a') ** 2 / 20e3 * 1e9)
    assert s.problema_5_19()['io [mA]'] == aprox(v(19, 'i', 'Vio') * 1e3)
    assert s.problema_5_20()['vo [V]'] == aprox(v(20, 'o'))
    assert s.problema_5_21()['vo [V]'] == aprox(v(21, 'o'))
    assert s.problema_5_22()['vo/vs'] == aprox(v(22, 'o'))
    assert s.ganancia_5_23(3e3, 7e3, 12e3) == aprox(v(23, 'o'))
    assert s.ganancia_5_24(1e3, 2e3, 3e3, 4e3, 5e3) == aprox(v(24, 'o'))


# --- Sección 5.5: amplificador no inversor ---

CIRCUITOS_5_5 = {
    25: ['Vp p 0 2', 'Ea o 0 p o 1e6', 'Ra o x 12k', 'Rb x 0 20k'],
    26: ['Vp p 0 0.4', 'Ra n 0 8k', 'Rb n o 2k', 'Rc o 0 5k', 'Ea o 0 p n 1e6'],
    27: ['Vs s 0 5', 'Ra s p 16', 'Rb p 0 24', 'Ea o 0 p o 1e6', 'Rc o x 8', 'Rd x 0 12'],
    28: ['Vp p 0 0.4', 'Ra n 0 10k', 'Rb n o 50k', 'Rc o 0 20k', 'Ea o 0 p n 1e6'],
    29: ['Vs s 0 1', 'Ra s p 3k', 'Rb p 0 7k', 'Rc n 0 3k', 'Rd n o 7k', 'Ea o 0 p n 1e6'],
    30: ['Vp p 0 1.2', 'Ea o 0 p o 1e6', 'Ra o x 60k', 'Rb x 0 30k', 'Rc x 0 20k'],
    31: ['Ia 0 a 4m', 'Ra a 0 3k', 'Rb a b 6k', 'Rc b 0 6k', 'Ea o 0 b o 1e6', 'Rd a o 12k'],
    32: ['Vp p 0 4m', 'Ra n 0 10k', 'Rb n o 50k', 'Ea o 0 p n 1e6', 'Rc o x 20k', 'Rd x 0 60k', 'Re x 0 30k'],
    33: ['Ia 0 a 1m', 'Ra a 0 4k', 'Rb n 0 2k', 'Vx n m 0', 'Rc m o 1k', 'Rd o 0 3k', 'Ea o 0 a n 1e6'],
    '34a': ['Va a 0 1', 'R1 a p 1k', 'R2 p 0 2k', 'R3 n 0 3k', 'R4 n o 4k', 'Ea o 0 p n 1e6'],
    '34b': ['R1 p 0 1k', 'Vb b 0 1', 'R2 b p 2k', 'R3 n 0 3k', 'R4 n o 4k', 'Ea o 0 p n 1e6'],
    35: ['Vp p 0 1', 'Ra n 0 10k', 'Rb n o 90k', 'Ea o 0 p n 1e6'],
    36: ['Vp p 0 1', 'R1 n 0 1k', 'R2 n o 3k', 'Ea o 0 p n 1e6', 'Io 0 o 1m'],
}  # fmt: skip


def test_5_25_a_5_36_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_5', CIRCUITOS_5_5)
    assert s.problema_5_25()['vo [V]'] == aprox(v(25, 'x'))
    assert s.problema_5_26()['io [mA]'] == aprox(v(26, 'o') / 5e3 * 1e3)
    assert s.problema_5_27()['vo [V]'] == aprox(v(27, 'x'))
    assert s.problema_5_28()['io [mA]'] == aprox(v(28, 'o') / 2e4 * 1e3)
    assert s.ganancia_5_29(3e3, 7e3) == aprox(v(29, 'o')) == aprox(7 / 3)
    r = s.problema_5_30()
    assert (r['ix [µA]'], r['p [µW]']) == (aprox(v(30, 'x') / 2e4 * 1e6), aprox(v(30, 'x') ** 2 / 2e4 * 1e6))
    assert s.problema_5_31()['ix [mA]'] == aprox(v(31, 'b') / 6e3 * 1e3)
    r = s.problema_5_32()
    assert r['ix [µA]'] == aprox((v(32, 'o') - v(32, 'x')) / 2e4 * 1e6)
    assert (r['vo [mV]'], r['p [nW]']) == (aprox(v(32, 'x') * 1e3), aprox(v(32, 'x') ** 2 / 6e4 * 1e9))
    r = s.problema_5_33()
    assert (r['ix [mA]'], r['p [mW]']) == (aprox(v(33, 'i', 'Vx') * 1e3), aprox(v(33, 'o') ** 2 / 3e3 * 1e3))
    assert s.ganancia_5_34(1e3, 2e3, 3e3, 4e3) == aprox((v('34a', 'o'), v('34b', 'o')))
    assert s.problema_5_35()['vo/vi'] == aprox(v(35, 'o'))
    # 5.36: con 1 mA inyectado en la salida, la tensión es la de vacío (1 + 3/1)·1 V: RTh = 0.
    assert v(36, 'o') == aprox(4.0) and s.problema_5_36()['RTh [Ω]'] == 0.0


# --- Sección 5.6: amplificador sumador ---

CIRCUITOS_5_6 = {
    37: ['Va a 0 1', 'Ra a n 10k', 'Vb b 0 2', 'Rb b n 20k', 'Vc 0 c 3', 'Rc c n 30k', 'Rf n o 30k',
         'Ea o 0 0 n 1e6'],
    38: ['Va a 0 10m', 'Ra a n 25k', 'Vb 0 b 20m', 'Rb b n 20k', 'Vc c 0 50m', 'Rc c n 10k', 'Vd 0 d 100m',
         'Rd d n 50k', 'Rf n o 50k', 'Ea o 0 0 n 1e6'],
    39: ['Va a 0 2', 'Ra a n 10k', 'Vb b 0 3', 'Rb b n 20k', 'Vc c 0 -1', 'Rc c n 50k', 'Rf n o 50k',
         'Ea o 0 0 n 1e6'],
    40: ['V1 a 0 1', 'Ra a p 5k', 'V2 b 0 2', 'Rb b p 5k', 'V3 c 0 4', 'Rc c p 5k', 'R1 o n 3k', 'R2 n 0 1k',
         'Ea o 0 p n 1e6'],
    41: ['Va a 0 1', 'Ra a n 40k', 'Vb b 0 2', 'Rb b n 40k', 'Vc c 0 3', 'Rc c n 40k', 'Vd d 0 4', 'Rd d n 40k',
         'Rf n o 10k', 'Ea o 0 0 n 1e6'],
    42: ['Va a 0 1', 'Ra a n 30k', 'Vb b 0 2', 'Rb b n 30k', 'Vc c 0 6', 'Rc c n 30k', 'Rf n o 10k',
         'Ea o 0 0 n 1e6'],
    43: ['Va a 0 1', 'Ra a n 12k', 'Vb b 0 2', 'Rb b n 12k', 'Vc c 0 3', 'Rc c n 12k', 'Vd d 0 6', 'Rd d n 12k',
         'Rf n o 3k', 'Ea o 0 0 n 1e6'],
    '44a': ['R3 0 n 3k', 'R4 n o 4k', 'V1 a 0 1', 'R1 a p 1k', 'R2 p 0 2k', 'Ea o 0 p n 1e6'],
    '44b': ['R3 0 n 3k', 'R4 n o 4k', 'R1 p 0 1k', 'V2 b 0 1', 'R2 b p 2k', 'Ea o 0 p n 1e6'],
    45: ['V1 p 0 1.5', 'V2 b 0 0.5', 'Ra b n 10k', 'Rb n o 20k', 'Ea o 0 p n 1e6'],
    46: ['V1 a 0 1', 'V2 b 0 0.4', 'V3 c 0 0.6', 'Ra b n1 10k', 'Rb n1 o1 10k', 'Ea o1 0 0 n1 1e6', 'Rc a n2 30k',
         'Rd o1 n2 30k', 'Re c n2 20k', 'Rf n2 o 10k', 'Eb o 0 0 n2 1e6'],
}  # fmt: skip


def test_5_37_a_5_46_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_6', CIRCUITOS_5_6)
    assert s.problema_5_37()['vo [V]'] == aprox(v(37, 'o'))
    assert s.problema_5_38()['vo [mV]'] == aprox(v(38, 'o') * 1e3)
    assert s.problema_5_39()['v2 [V]'] == 3.0 and v(39, 'o') == aprox(-16.5)
    assert s.ganancia_5_40(5e3, 3e3, 1e3) * 7 == aprox(v(40, 'o'))
    r = s.problema_5_41()
    assert r['vo con 1, 2, 3, 4 V [V]'] == aprox(v(41, 'o')) == aprox(-2.5)
    assert s.problema_5_42()['Rf [kΩ]'] == 10.0 and v(42, 'o') == aprox(-3.0)
    assert s.problema_5_43()['Rf [kΩ]'] == 3.0 and v(43, 'o') == aprox(-3.0)
    assert s.ganancia_5_44(1e3, 2e3, 3e3, 4e3) == aprox((v('44a', 'o'), v('44b', 'o')))
    assert v(45, 'o') == aprox(3 * 1.5 - 2 * 0.5)
    assert s.problema_5_45()['vo con v1 = v2 = 1 V [V]'] == aprox(1.0)
    assert v(46, 'o') == aprox(-((1 - 0.4) / 3 + 0.6 / 2))
    assert s._nodal(s.circuito_5_46(1.0, 0.4, 0.6))['o'] == aprox(v(46, 'o'))


# --- Sección 5.7: amplificador diferencial ---

R13 = f'{10e3 / 3!r}'
R24 = f'{20e3 / 3!r}'
CIRCUITOS_5_7 = {
    47: ['Va a 0 1', 'Ra a n 2k', 'Rb n o 30k', 'Vb b 0 2', 'Rc b p 2k', 'Rd p 0 20k', 'Ea o 0 p n 1e6'],
    48: ['Vs l 0 5m', 'Ra l t 10k', 'Rb t 0 30k', 'Rc l b 40k', 'Rd b 0 60k', 'Re t n 20k', 'Rf n o 80k',
         'Rg b p 20k', 'Rh p 0 80k', 'Ea o 0 p n 1e6'],
    '49d': ['Va a 0 0', f'Ra a n {R13}', f'Rb n o {R24}', 'Vb b 0 1', f'Rc b p {R13}', f'Rd p 0 {R24}',
            'Ea o 0 p n 1e6'],
    '49c': ['Va a 0 1', f'Ra a n {R13}', f'Rb n o {R24}', 'Vb b 0 1', f'Rc b p {R13}', f'Rd p 0 {R24}',
            'Ea o 0 p n 1e6'],
    '50a': ['Va a 0 1', 'Ra a n 10k', 'Rb n o 20k', 'Vb b 0 1.7', 'Rc b p 10k', 'Rd p 0 20k', 'Ea o 0 p n 1e6'],
    '50b': ['Va a 0 1', 'Vb b 0 1.7', 'Ra b n1 10k', 'Rb n1 o1 10k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 10k',
            'Rd a n2 10k', 'Re n2 o 20k', 'Eb o 0 0 n2 1e6'],
    51: ['Va a 0 1.7', 'Vb b 0 1', 'Ra a n1 10k', 'Rb n1 o1 10k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 10k',
         'Rd b n2 10k', 'Re n2 o 10k', 'Eb o 0 0 n2 1e6'],
    52: ['V1 a 0 1', 'V2 b 0 2', 'V3 c 0 3', 'V4 d 0 4', 'Ra a n1 20', 'Rb b n1 10', 'Rc n1 o1 40',
         'Ea o1 0 0 n1 1e6', 'Rd o1 n2 50', 'Re c n2 10', 'Rf d n2 50', 'Rg n2 o 50', 'Eb o 0 0 n2 1e6'],
    '53a': ['Vt t 0 0', 'Vb b 0 1', 'Ra t n 10k', 'Rb n o 30k', 'Rc b p 10k', 'Rd p 0 30k', 'Ea o 0 p n 1e6'],
    '53b': ['Vt t 0 0', 'Vb b 0 1', 'Ra t x 5k', 'Rb x n 5k', 'Rc b y 5k', 'Rd y p 5k', 'Rg x y 5k',
            'Re n o 30k', 'Rf p 0 30k', 'Ea o 0 p n 1e6'],
    '53c': ['Vt t 0 1', 'Vb b 0 0', 'Ra t n 10k', 'Rb b p 10k', 'Rc n u 15k', 'Rd u o 15k', 'Rg u w 5k',
            'Re p w 15k', 'Rf w 0 15k', 'Ea o 0 p n 1e6'],
}  # fmt: skip


def test_5_47_a_5_53_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_7', CIRCUITOS_5_7)
    assert s.problema_5_47()['vo [V]'] == aprox(v(47, 'o'))
    assert s.problema_5_48()['vo [mV]'] == aprox(v(48, 'o') * 1e3)
    assert v('49d', 'o') == aprox(2.0)
    r = s.problema_5_49()
    for fuente in ('Va', 'Vb'):
        assert 1.0 / abs(v('49c', 'i', fuente)) == aprox(r['Rent en modo común [kΩ]'] * 1e3) == aprox(10e3)
    assert v('50a', 'o') == aprox(1.4) and v('50b', 'o') == aprox(1.4)
    assert s._nodal(s.circuito_5_50b(1.0, 1.7))['o'] == aprox(1.4)
    assert v(51, 'o') == aprox(0.7) and s._nodal(s.circuito_5_51(1.7, 1.0))['o'] == aprox(0.7)
    assert v(52, 'o') == aprox(2 * 1 + 4 * 2 - 5 * 3 - 4)
    assert s._nodal(s.circuito_5_52(1.0, 2.0, 3.0, 4.0))['o'] == aprox(v(52, 'o'))
    r1, r2, rg = 10e3, 30e3, 5e3
    assert v('53a', 'o') == aprox(r2 / r1)
    assert v('53b', 'o') == aprox(r2 / r1 / (1 + r1 / (2 * rg)))
    assert v('53c', 'o') == aprox(-r2 / r1 * (1 + r2 / (2 * rg)))
    for caso in 'abc':
        assert s._nodal(s.circuito_5_53(caso, r1, r2, rg))['o'] == aprox(v(f'53{caso}', 'o'))


# --- Sección 5.8: circuitos del amplificador operacional en cascada ---

CIRCUITOS_5_8 = {
    54: ['Vs s 0 1', 'Ra s n1 10k', 'Rb n1 o1 10k', 'Rc n1 o 10k', 'Ea o1 0 0 n1 1e6', 'Rd n2 0 10k',
         'Re n2 o 10k', 'Eb o 0 o1 n2 1e6'],
    56: ['Vs s 0 1', 'Ra s n1 1k', 'Rb n1 o1 10k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 20k', 'Rd n2 o 40k',
         'Eb o 0 0 n2 1e6'],
    57: ['Va a 0 1', 'Ra a n1 25k', 'Rb n1 o1 50k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 100k', 'Vb b 0 0.25',
         'Rd b n2 50k', 'Re n2 o2 100k', 'Eb o2 0 0 n2 1e6', 'Rf n3 0 50k', 'Rg n3 o 100k', 'Ec o 0 o2 n3 1e6'],
    58: ['Vs s 0 0.6', 'Ra s a 1k', 'Rb a 0 3k', 'Ea o1 0 a o1 1e6', 'Rc o1 n2 2k', 'Rd a n2 5k', 'Re n2 o 10k',
         'Eb o 0 0 n2 1e6', 'Vio 0 m 0', 'Rf m o 4k'],
    59: ['Vs p 0 1', 'Ra n1 0 10k', 'Rb n1 o1 20k', 'Ea o1 0 p n1 1e6', 'Rc o1 n2 10k', 'Rd n2 o 40k',
         'Eb o 0 0 n2 1e6'],
    60: ['Vs s 0 1', 'Ra s n1 5k', 'Rb n1 o1 10k', 'Rc n1 o 4k', 'Ea o1 0 0 n1 1e6', 'Rd n2 0 10k',
         'Re n2 o 2k', 'Eb o 0 o1 n2 1e6'],
    61: ['Va a 0 0.4', 'Ra a n1 10k', 'Rb n1 o1 20k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 20k', 'Vb b 0 -0.2',
         'Rd b n2 10k', 'Re n2 o 40k', 'Eb o 0 0 n2 1e6'],
    62: ['Vs s 0 1', 'R1 s n1 1k', 'R2 n1 o1 2k', 'Rf n1 o 5k', 'Ea o1 0 0 n1 1e6', 'R3 o1 p2 3k', 'R4 p2 0 4k',
         'Eb o 0 p2 o 1e6'],
    63: ['Vs s 0 1', 'R1 s n1 1k', 'R6 s n2 6k', 'R2 n1 o1 2k', 'R3 n1 o 3k', 'Ea o1 0 0 n1 1e6', 'R5 o1 n2 5k',
         'R4 n2 o 4k', 'Eb o 0 0 n2 1e6'],
    64: ['Vs s 0 1', 'R1 s n1 1k', 'R2 s n2 2k', 'Ra n1 o1 3k', 'R4 n1 o 4k', 'Ea o1 0 0 n1 1e6', 'Rb o1 n2 3k',
         'R3 n2 o 5k', 'Eb o 0 0 n2 1e6'],
    65: ['Vs s 0 6m', 'Ra s p1 50k', 'Ea o1 0 p1 o1 1e6', 'Rb o1 n2 10k', 'Rc n2 o2 30k', 'Eb o2 0 0 n2 1e6',
         'Rd o2 p3 20k', 'Re n3 0 40k', 'Rf n3 o 8k', 'Ec o 0 p3 n3 1e6'],
    66: ['Vc c 0 4', 'Ra c n1 20k', 'Rb n1 o1 40k', 'Ea o1 0 0 n1 1e6', 'Va a 0 6', 'Rc a n2 25k', 'Rd o1 n2 20k',
         'Vb b 0 2', 'Re b n2 10k', 'Rf n2 o 100k', 'Eb o 0 0 n2 1e6'],
    67: ['Va a 0 0.4', 'Ea oa 0 a oa 1e6', 'Vb b 0 0.2', 'Eb ob 0 b ob 1e6', 'Ra oa n1 20k', 'Rb n1 o1 80k',
         'Ec o1 0 0 n1 1e6', 'Rc o1 n2 40k', 'Rd ob n2 20k', 'Re n2 o 80k', 'Ed o 0 0 n2 1e6'],
    68: ['Vs s 0 10m', 'Ra s n1 5k', 'Rb n1 o1 15k', 'Ea o1 0 0 n1 1e6', 'Rc n2 0 2k', 'Rd n2 o 6k',
         'Eb o 0 o1 n2 1e6', 'Re o 0 1k'],
    69: ['Vs s 0 10m', 'Ra s n1 5k', 'Rb n1 o1 15k', 'Ea o1 0 0 n1 1e6', 'Rc n2 0 2k', 'Rd n2 o 6k',
         'Eb o 0 o1 n2 1e6', 'Re o 0 1k', 'Rf n1 o 10k'],
    70: ['V1 x1 0 1', 'V2 x2 0 2', 'Ra x1 na 10k', 'Rb x2 na 10k', 'Rc na oa 30k', 'Ea oa 0 0 na 1e6',
         'V3 x3 0 3', 'V4 x4 0 4', 'Rd x3 nb 10k', 'Re x4 nb 10k', 'Rf nb ob 20k', 'Eb ob 0 0 nb 1e6',
         'Rg oa nc 20k', 'Rh nc o 40k', 'Ri ob pc 60k', 'Rj pc 0 10k', 'Ec o 0 pc nc 1e6'],
    71: ['Va a 0 2', 'Ra a n1 5k', 'Rb n1 o1 20k', 'Rc p1 0 10k', 'Ea o1 0 p1 n1 1e6', 'Vb b 0 3',
         'Eb of 0 b of 1e6', 'Rd of p2 10k', 'Re n2 0 30k', 'Rf n2 o2 50k', 'Ec o2 0 p2 n2 1e6', 'Rg o1 n3 40k',
         'Rh o2 n3 80k', 'Ri n3 o 100k', 'Rj p3 0 20k', 'Ed o 0 p3 n3 1e6'],
    72: ['Vs s 0 0.4', 'Ra s p1 20k', 'Ea o1 0 p1 o1 1e6', 'Rb o1 n2 100k', 'Rc n2 o 250k', 'Eb o 0 0 n2 1e6',
         'Rd o 0 2k'],
    73: ['Vs s 0 1.8', 'Ra s p1 5k', 'Rb n1 0 10k', 'Rc n1 o1 50k', 'Ea o1 0 p1 n1 1e6', 'Eb o 0 o1 o 1e6',
         'Rd o 0 4k'],
    74: ['Va a 0 0.6', 'Ra a n1 10k', 'Rb n1 o1 100k', 'Ea o1 0 0 n1 1e6', 'Vb b 0 0.4', 'Rc b n2 1.6k',
         'Rd n2 o2 32k', 'Eb o2 0 0 n2 1e6', 'Vio o1 m 0', 'Re m o2 20k'],
}  # fmt: skip


def test_5_54_a_5_74_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_8', CIRCUITOS_5_8)
    assert s.problema_5_54()['vo/vs'] == aprox(v(54, 'o'))
    r = s.problema_5_55()
    assert 20 * np.log10(r['A1 = A2'] ** 2 * r['A3']) == pytest.approx(42.0)
    assert r['A3'] == pytest.approx(r['A1 = A2'] / 4)
    assert s.problema_5_56()['vo/vi'] == aprox(v(56, 'o'))
    assert v(57, 'o') == aprox(6 * 1 - 6 * 0.25)
    assert s._nodal(s.circuito_5_57(1.0, 0.25))['o'] == aprox(v(57, 'o'))
    assert s.problema_5_58()['io [mA]'] == aprox(v(58, 'i', 'Vio') * 1e3)
    assert s.problema_5_59()['vo/vs'] == aprox(v(59, 'o'))
    assert s.problema_5_60()['vo/vi'] == aprox(v(60, 'o'))
    assert s.problema_5_61()['vo [V]'] == aprox(v(61, 'o'))
    assert s.ganancia_5_62(1e3, 2e3, 3e3, 4e3, 5e3) == aprox(v(62, 'o'))
    assert s.ganancia_5_63(1e3, 2e3, 3e3, 4e3, 5e3, 6e3) == aprox(v(63, 'o'))
    assert s.ganancia_5_64(1 / 1e3, 1 / 2e3, 1 / 5e3, 1 / 4e3, 1 / 3e3) == aprox(v(64, 'o'))
    assert s.problema_5_65()['vo [mV]'] == aprox(v(65, 'o') * 1e3)
    for n in (66, 67, 70, 71):
        assert getattr(s, f'problema_5_{n}')()['vo [V]'] == aprox(v(n, 'o')), n
    for n in (68, 69):
        assert getattr(s, f'problema_5_{n}')()['vo [mV]'] == aprox(v(n, 'o') * 1e3), n
    for n in (72, 73):
        assert getattr(s, f'problema_5_{n}')()['vL [V]'] == aprox(v(n, 'o')), n
    assert s.problema_5_74()['io [mA]'] == aprox(v(74, 'i', 'Vio') * 1e3)


# --- Sección 5.9: PSpice (netlists en archivos .cir) ---


def test_5_75_a_5_81_netlists(spice):
    v = spice(AQUI / 'problema-5-75.cir')
    r = s.problema_5_75()
    assert (r['vo [V]'], r['i [mA]']) == (exacto(v['o']), exacto(v['vi#branch'] * 1e3))
    assert r['vo/vs'] == exacto(v['o'] / 2)
    v = spice(AQUI / 'problema-5-76.cir')
    assert s.problema_5_76()['io [mA]'] == exacto(v['vio#branch'] * 1e3)
    v = spice(AQUI / 'problema-5-77.cir')
    assert s.problema_5_77()['vo [mV]'] == exacto(v['o'] * 1e3)
    assert s.problema_5_78()['vo [V]'] == aprox(spice(AQUI / 'problema-5-78.cir')['o'])
    assert s.problema_5_79()['vo [V]'] == aprox(spice(AQUI / 'problema-5-79.cir')['o'])
    assert s.problema_5_80()['vo [V]'] == aprox(spice(AQUI / 'problema-5-80.cir')['o'])
    v = spice(AQUI / 'problema-5-81.cir')
    r = s.problema_5_81()
    assert (r['vo [mV]'], r['io [µA]']) == (exacto(v['o'] * 1e3), exacto(v['vio#branch'] * 1e6))


def test_notas_de_pspice_nombran_archivos_que_existen():
    for n in range(75, 82):
        nota = getattr(s, f'problema_5_{n}')()['nota']
        archivo = re.search(r'problema-5-\d+\.cir', nota).group(0)
        assert archivo == f'problema-5-{n}.cir' and (AQUI / archivo).is_file()


# --- Sección 5.10: aplicaciones ---


def escalera(palabra, final):
    """Netlist de la escalera de la figura 5.103 con Rf = 12 kΩ, R = 10 kΩ y el resistor final dado."""
    lineas = ['Rf a o 12k', 'Ea o 0 0 a 1e6', f'Rt d 0 {final}']
    for k, (bit, nodo) in enumerate(zip(palabra, 'abcd', strict=True)):
        lineas += [f'V{k} x{k} 0 {bit}', f'Rb{k} x{k} {nodo} 20k']
    return lineas + ['Rab a b 10k', 'Rbc b c 10k', 'Rcd c d 10k']


def cda(palabra):
    """Netlist del CDA de seis bits del problema 5.83."""
    lineas = ['Rf n o 10k', 'Ea o 0 0 n 1e6']
    for k, bit in enumerate(palabra):
        lineas += [f'V{k} x{k} 0 {bit}', f'R{k} x{k} n {10 * 2**k}k']
    return lineas


CIRCUITOS_5_10 = {
    **{f'83{p}': cda(p) for p in ('100110', '011011', '111111')},
    **{f'84{p}r': escalera(p, '10k') for p in ('1011', '0101', '1000', '0100', '0010', '0001')},
    **{f'84{p}d': escalera(p, '20k') for p in ('1011', '0101')},
    85: ['Vs p 0 2', 'Ra n 0 40k', 'Rb n o 160k', 'Rc o 0 10k', 'Ea o 0 p n 1e6'],
    # 5.86: amplificador de instrumentación de tres amplificadores con ganancia (1 + 2·99.5k/1k)(10k/10k) = 200.
    '86a': ['V1 i1 0 0.402', 'V2 i2 0 0.386', 'Ea o1 0 i1 n1 1e6', 'Eb o2 0 i2 n2 1e6', 'Ra n1 o1 99.5k',
            'Rb n1 n2 1k', 'Rc n2 o2 99.5k', 'Rd o1 n3 10k', 'Re n3 o 10k', 'Rf o2 p3 10k', 'Rg p3 0 10k',
            'Ec o 0 p3 n3 1e6'],
    '86b': ['V1 i1 0 1.002', 'V2 i2 0 1.011', 'Ea o1 0 i1 n1 1e6', 'Eb o2 0 i2 n2 1e6', 'Ra n1 o1 99.5k',
            'Rb n1 n2 1k', 'Rc n2 o2 99.5k', 'Rd o1 n3 10k', 'Re n3 o 10k', 'Rf o2 p3 10k', 'Rg p3 0 10k',
            'Ec o 0 p3 n3 1e6'],
    # 5.87 con R1 = 1k, R2 = 4k, R3 = 4k, R4 = 1k (R4/R3 = R1/R2): restador de ganancia 1.25.
    87: ['V1 a 0 0.3', 'Ea o1 0 a n1 1e6', 'R1 n1 0 1k', 'R2 n1 o1 4k', 'R3 o1 n2 4k', 'R4 n2 o 1k', 'V2 b 0 1.1',
         'Eb o 0 b n2 1e6'],
    88: ['Vs l 0 1', 'Ra l t 20k', 'Rb t 0 30k', 'Rc l b 40k', 'Rd b 0 80k', 'Ea o1 0 t n1 1e6', 'Re n1 o1 10k',
         'Rf n1 n2 2k', 'Rg n2 o2 10k', 'Eb o2 0 b n2 1e6', 'Rh o1 n3 25k', 'Ri n3 o 500k', 'Rj o2 p3 25k',
         'Rk p3 0 500k', 'Ec o 0 p3 n3 1e6'],
}  # fmt: skip


def test_5_82_a_5_88_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_5_10', CIRCUITOS_5_10)
    r = s.problema_5_82()
    assert sum(r['pesos del MSB al LSB [V]']) == pytest.approx(7.75)
    r = s.problema_5_83()
    assert -v(f'83{r["a) palabra V1…V6"]}', 'o') == aprox(1.1875)
    assert (r['b) −Vo [V]'], r['c) −Vo máx [V]']) == (aprox(-v('83011011', 'o')), aprox(-v('83111111', 'o')))
    r = s.problema_5_84()
    pesos = [-v(f'84{p}r', 'o') for p in ('1000', '0100', '0010', '0001')]
    assert pesos == aprox([1.2 * x for x in (1 / 2, 21 / 85, 10 / 85, 4 / 85)])
    for p in ('1011', '0101'):
        assert r[f'b) −Vo {p}, figura [V]'] == aprox(-v(f'84{p}r', 'o'))
        formula = 12e3 * sum(int(b) / (2e4 * 2**k) for k, b in enumerate(p))
        assert r[f'b) −Vo {p}, con 2R al final [V]'] == aprox(-v(f'84{p}d', 'o')) == aprox(formula)
    assert s.problema_5_85()['R [kΩ]'] == 160.0 and v(85, 'o') ** 2 / 10e3 == aprox(10e-3)
    r = s.problema_5_86()
    # La primera etapa tiene ganancia 200: con A = 10⁶ la netlist se aparta del ideal en 2×10⁻⁴.
    assert (r['a) vo [V]'], r['b) vo [V]']) == (aprox(v('86a', 'o'), 1e-3), aprox(v('86b', 'o'), 1e-3))
    c1, c2 = s.ganancia_5_87(1e3, 4e3, 4e3, 1e3)
    assert c1 * 0.3 + c2 * 1.1 == aprox(v(87, 'o')) == aprox(1.25 * (1.1 - 0.3))
    assert s.problema_5_88()['vo/vi'] == aprox(v(88, 'o'))


# --- Problemas de mayor extensión ---

CIRCUITOS_MAYOR = {
    89: ['Vs s 0 1.5', 'Ra s n1 10k', 'Rb n1 o1 120k', 'Ea o1 0 0 n1 1e6', 'Rc o1 n2 10k', 'Vb bat 0 6',
         'Rd bat n2 6k', 'Re n2 o 10k', 'Eb o 0 0 n2 1e6'],
    90: ['Is 0 a 1m', 'Ra a 0 5k', 'Rb a o 20k', 'Rc o b 4k', 'Vio b m 0', 'Rd m 0 2k', 'Ea o 0 b a 1e6'],
    91: ['Is 0 a 1m', 'Ea o 0 a o 1e6', 'R1 a c 8k', 'Ra o c 1k', 'Vio c m 0', 'Rb m 0 1k'],
    92: ['Vs s 0 1', 'Ra n1 0 30k', 'Rb n1 o1 60k', 'Ea o1 0 s n1 1e6', 'Rc s n2 20k', 'Rd n2 o2 50k',
         'Eb o2 0 0 n2 1e6', 'Rl o1 o2 10k'],
    # 5.93 con R1R4 = R2R3 (1k·6k = 2k·3k) y dos cargas; luego con la condición impresa (2k·3k = 1k·6k).
    '93a': ['Vs s 0 1', 'R1 s n 1k', 'R3 n o 3k', 'R4 o b 6k', 'R2 b 0 2k', 'Rl b 0 1k', 'Ea o 0 b n 1e6'],
    '93b': ['Vs s 0 1', 'R1 s n 1k', 'R3 n o 3k', 'R4 o b 6k', 'R2 b 0 2k', 'Rl b 0 5k', 'Ea o 0 b n 1e6'],
    '93c': ['Vs s 0 1', 'R1 s n 2k', 'R3 n o 1k', 'R4 o b 6k', 'R2 b 0 3k', 'Rl b 0 1k', 'Ea o 0 b n 1e6'],
    '93d': ['Vs s 0 1', 'R1 s n 2k', 'R3 n o 1k', 'R4 o b 6k', 'R2 b 0 3k', 'Rl b 0 5k', 'Ea o 0 b n 1e6'],
}  # fmt: skip


def test_5_89_a_5_93_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'mayor_extension', CIRCUITOS_MAYOR)
    assert v(89, 'o') == aprox(12 * 1.5 - 10)
    assert s._nodal(s.circuito_5_89(1.5))['o'] == aprox(v(89, 'o'))
    assert s.problema_5_90()['io/is'] == aprox(v(90, 'i', 'Vio') / 1e-3)
    assert s.problema_5_91()['io/is'] == aprox(v(91, 'i', 'Vio') / 1e-3)
    assert s.problema_5_92()['vo/vi'] == aprox(v(92, 'o1') - v(92, 'o2'))
    # Con R1R4 = R2R3 la corriente de carga no depende de RL y vale −vi/R2.
    il = [v(f'93{k}', 'b') / rl for k, rl in (('a', 1e3), ('b', 5e3))]
    assert il == aprox([-1 / 2e3, -1 / 2e3])
    # Con la condición impresa sí depende de RL, y coincide con la expresión general del módulo.
    for k, rl in (('c', 1e3), ('d', 5e3)):
        r1, r2, r3, r4 = 2e3, 3e3, 1e3, 6e3
        general = (r3 / r1) / (rl * (r3 / r1 - r4 / r2) - r4)
        assert v(f'93{k}', 'b') / rl == aprox(general)
        assert s._nodal(s.circuito_5_93(r1, r2, r3, r4, rl))['b'] / rl == aprox(general)
    assert v('93c', 'b') / 1e3 != pytest.approx(v('93d', 'b') / 5e3, rel=1e-2)
