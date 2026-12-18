"""Pruebas de las soluciones del capítulo 4: completitud y una comprobación independiente por problema.

Las comprobaciones siguen otro camino que la solución: los circuitos se vuelven a escribir a mano como netlists de
ngspice (nodos con el número del problema como sufijo) y se simulan completos, sin superposición, transformaciones
ni equivalentes. Para los equivalentes de Thevenin y Norton, cada circuito se simula tres veces: con los terminales
abiertos (v_oc), en cortocircuito (i_sc, con una fuente de 0 V) y con 1 A inyectado entre ellos (R_Th = v − v_oc),
y se comprueba además que R_Th = v_oc/i_sc cuando ambas son distintas de cero.
"""

import inspect
import math
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap04 as s

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap04'


def correr(spice, tmp_path, nombre, lineas):
    """Corre en ngspice el circuito de las líneas dadas, con análisis .op, y devuelve sus valores."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.op', '.end', '']), encoding='utf-8')
    return spice(ruta)


def equivalentes_spice(spice, tmp_path, nombre, casos):
    """Simula cada caso {clave: (plantilla, a, b)} abierto, en corto y con 1 A de prueba.

    La plantilla es una lista de líneas de netlist con «{s}» donde va el sufijo de la copia (en los nombres de los
    elementos y de los nodos; el nodo 0 es común). Devuelve {clave: (v_oc, i_sc, R_Th)}, con i_sc de a hacia b por el
    cortocircuito.
    """
    lineas = []
    for clave, (plantilla, a, b) in casos.items():
        for copia in 'ocp':
            lineas += [linea.format(s=f'{clave}{copia}') for linea in plantilla]

        def nodo(n, copia, clave=clave):
            return '0' if n == '0' else f'{n}{clave}{copia}'

        lineas.append(f'Vcorto{clave} {nodo(a, "c")} {nodo(b, "c")} 0')
        lineas.append(f'Iprueba{clave} {nodo(b, "p")} {nodo(a, "p")} 1')
    v = correr(spice, tmp_path, nombre, lineas)
    resultado = {}
    for clave, (_, a, b) in casos.items():

        def tension(n, copia, clave=clave):
            return 0.0 if n == '0' else v[f'{n}{clave}{copia}'.lower()]

        voc = tension(a, 'o') - tension(b, 'o')
        isc = v[f'vcorto{clave}#branch'.lower()]
        rth = tension(a, 'p') - tension(b, 'p') - voc
        if abs(voc) > 1e-9:
            assert voc / isc == pytest.approx(rth, rel=1e-6), clave
        else:
            assert isc == pytest.approx(0.0, abs=1e-12), clave
        resultado[clave] = (voc, isc, rth)
    return resultado


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_4_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 99))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_4_{n}')()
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


def test_superposicion_suma_los_aportes():
    """El total de cada problema de superposición es la suma de los aportes listados."""
    for n in range(8, 20):
        r = getattr(s, f'problema_4_{n}')()
        totales = [k for k in r if k not in ('metodo', 'nota') and ' por ' not in k and k != 'p 3 Ω [W]']
        for total in totales:
            nombre, unidad = total.split(' [')
            aportes = [v for k, v in r.items() if k.startswith(f'{nombre} por ') and k.endswith(f'[{unidad}')]
            assert len(aportes) >= 2 and sum(aportes) == pytest.approx(r[total]), (n, total)


# --- Sección 4.2: linealidad ---


def test_4_1_a_4_7_spice(spice, tmp_path):
    v = correr(
        spice,
        tmp_path,
        'seccion_4_2',
        [
            'V1 a1 0 10', 'R1a a1 b1 1', 'R1b b1 0 8', 'R1c b1 c1 5', 'R1d c1 0 3',
            'I2 0 a2 1u', 'R2a a2 0 8', 'R2b a2 b2 5', 'R2c b2 0 6', 'R2d b2 c2 4', 'R2e c2 0 2',
            'V3 a3 0 10', 'R3a a3 d3 1', 'R3b a3 b3 1', 'R3c b3 0 1', 'R3d b3 d3 1', 'R3e d3 0 1',
            'V3c a3c 0 10', 'R3ca a3c d3c 10', 'R3cb a3c b3c 10', 'R3cc b3c 0 10', 'R3cd b3c d3c 10',
            'R3ce d3c 0 10',
            'I4 0 b4 9', 'R4a b4 0 4', 'R4b b4 a4 2', 'R4c a4 0 6', 'R4d a4 0 3',
            'V5 a5 0 15', 'R5a a5 b5 2', 'R5b b5 0 6', 'R5c b5 c5 3', 'R5d c5 0 6', 'R5e c5 d5 2', 'R5f d5 0 4',
            'V7 a7 0 4', 'R7a a7 b7 1', 'R7b b7 0 3', 'R7c b7 c7 4', 'R7d c7 0 2',
        ],
    )  # fmt: skip
    assert v['c1'] / 3 == pytest.approx(s.problema_4_1()['io con 10 V [A]'])
    assert v['c2'] * 1e6 == pytest.approx(s.problema_4_2()['vo con 1 µA [µV]'])
    r = s.problema_4_3()
    assert v['d3'] == pytest.approx(r['b) vo [V]']) and v['d3'] / 1 == pytest.approx(r['b) io [A]'])
    assert v['d3c'] == pytest.approx(r['c) vo [V]']) and v['d3c'] / 10 == pytest.approx(r['c) io [A]'])
    assert r['a) vo [V]'] * 10 == pytest.approx(v['d3'])
    assert v['a4'] / 6 == pytest.approx(s.problema_4_4()['io [A]'])
    assert v['c5'] == pytest.approx(s.problema_4_5()['vo [V]'])
    assert v['c7'] == pytest.approx(s.problema_4_7()['Vo [V]'])


def test_4_6_tabla_lineal():
    r = s.problema_4_6()
    tabla = [(12.0, 4.0), (r['experimento 2: Vs [V]'], 16.0), (1.0, r['experimento 3: Vo [V]']),
             (r['experimento 4: Vs [V]'], -2.0)]  # fmt: skip
    cocientes = [vo / vs for vs, vo in tabla]
    assert cocientes == pytest.approx([cocientes[0]] * 4)


# --- Sección 4.3: superposición frente al circuito completo ---


def test_4_8_a_4_19_spice(spice, tmp_path):
    v = correr(
        spice,
        tmp_path,
        'seccion_4_3',
        [
            'R8a o8 l8 4', 'R8b l8 0 5', 'R8c o8 m8 3', 'V8a m8 0 9', 'R8d o8 r8 1', 'V8b r8 0 3',
            'I9 0 t9 6', 'R9a t9 m9 2', 'R9b t9 m9 2', 'R9c m9 0 1', 'R9d t9 r9 4', 'V9 r9 0 18',
            'V10 p10 0 4', 'R10 p10 x10 10', 'E10 x10 a10 a10 0 3', 'I10 0 a10 2',
            'I11 0 l11 6', 'R11a l11 0 40', 'Vi11 l11 k11 0', 'R11b k11 m11 10', 'F11 0 m11 Vi11 4',
            'R11c m11 r11 20', 'V11 0 r11 30',
            'V12a a12 0 12', 'R12a a12 b12 6', 'R12b b12 0 3', 'R12c b12 c12 5', 'R12d c12 0 12', 'R12e c12 d12 4',
            'V12b d12 0 19', 'I12 c12 b12 2',
            'I13a 0 n13 2', 'R13a n13 0 10', 'I13b n13 r13 4', 'R13b n13 p13 8', 'V13 p13 r13 12', 'R13c r13 0 5',
            'V14 l14 0 20', 'R14a l14 r14 6', 'I14a r14 l14 2', 'R14b l14 m14 4', 'I14b 0 m14 1', 'R14c m14 r14 2',
            'R14d r14 0 3',
            'V15a t15 p15 20', 'R15a p15 0 2', 'R15b t15 m15 1', 'I15 t15 m15 2', 'R15c m15 0 3', 'R15d t15 q15 4',
            'V15b 0 q15 16',
            'V16 a16 0 12', 'R16a a16 b16 4', 'R16b b16 0 10', 'R16c b16 c16 3', 'I16a c16 b16 4', 'R16d c16 d16 2',
            'R16e d16 0 5', 'I16b 0 d16 2',
            'V17a a17 0 90', 'R17a a17 b17 30', 'R17b b17 0 60', 'R17c b17 c17 10', 'I17 0 c17 6', 'R17d c17 0 30',
            'R17e c17 e17 20', 'V17b e17 0 40',
            'V18 a18 0 10', 'R18a a18 b18 2', 'I18 0 b18 2', 'R18b b18 c18 1', 'G18 b18 c18 c18 0 0.5',
            'R18c c18 0 4',
            'Vi19 t19 k19 0', 'R19a k19 0 2', 'I19a 0 t19 6', 'I19b br19 t19 4', 'R19b t19 br19 8',
            'H19 br19 0 Vi19 4',
        ],
    )  # fmt: skip
    assert v['o8'] == pytest.approx(s.problema_4_8()['Vo [V]'])
    assert v['m9'] == pytest.approx(s.problema_4_9()['vo [V]'])
    assert v['a10'] == pytest.approx(s.problema_4_10()['Vab [V]'])
    r = s.problema_4_11()
    assert v['vi11#branch'] == pytest.approx(r['io [A]']) and v['l11'] - v['m11'] == pytest.approx(r['vo [V]'])
    assert v['b12'] - v['c12'] == pytest.approx(s.problema_4_12()['vo [V]'])
    assert v['r13'] == pytest.approx(s.problema_4_13()['vo [V]'])
    assert v['r14'] == pytest.approx(s.problema_4_14()['vo [V]'])
    r = s.problema_4_15()
    assert v['m15'] / 3 == pytest.approx(r['i [A]']) and v['m15'] ** 2 / 3 == pytest.approx(r['p 3 Ω [W]'])
    assert (v['a16'] - v['b16']) / 4 == pytest.approx(s.problema_4_16()['io [A]'])
    assert v['b17'] - v['c17'] == pytest.approx(s.problema_4_17()['vx [V]'])
    assert v['c18'] == pytest.approx(s.problema_4_18()['Vo [V]'])
    assert v['t19'] - v['br19'] == pytest.approx(s.problema_4_19()['vx [V]'])


def test_4_12_y_4_17_aportes_por_separado(spice, tmp_path):
    """Cada aporte, simulado con las demás fuentes apagadas (tensión en 0 V, corriente en 0 A)."""

    red_4_12 = [
        'V12a{s} a{s} 0 {f[0]}',
        'R12a{s} a{s} b{s} 6',
        'R12b{s} b{s} 0 3',
        'R12c{s} b{s} c{s} 5',
        'R12d{s} c{s} 0 12',
        'R12e{s} c{s} d{s} 4',
        'V12b{s} d{s} 0 {f[1]}',
        'I12{s} c{s} b{s} {f[2]}',
    ]
    red_4_17 = [
        'V17a{s} a{s} 0 {f[0]}',
        'R17a{s} a{s} b{s} 30',
        'R17b{s} b{s} 0 60',
        'R17c{s} b{s} c{s} 10',
        'I17{s} 0 c{s} {f[1]}',
        'R17d{s} c{s} 0 30',
        'R17e{s} c{s} e{s} 20',
        'V17b{s} e{s} 0 {f[2]}',
    ]
    copias = [
        (red_4_12, 'x', (12, 0, 0)),
        (red_4_12, 'y', (0, 19, 0)),
        (red_4_12, 'z', (0, 0, 2)),
        (red_4_17, 'u', (90, 0, 0)),
        (red_4_17, 'w', (0, 6, 0)),
        (red_4_17, 'q', (0, 0, 40)),
    ]
    lineas = [linea.format(s=sufijo, f=fuentes) for red, sufijo, fuentes in copias for linea in red]  # fmt: skip
    v = correr(spice, tmp_path, 'aportes', lineas)
    r = s.problema_4_12()
    for sufijo, fuente in zip('xyz', ('12 V', '19 V', '2 A'), strict=True):
        assert v[f'b{sufijo}'] - v[f'c{sufijo}'] == pytest.approx(r[f'vo por {fuente} [V]'])
    r = s.problema_4_17()
    for sufijo, fuente in zip('uwq', ('90 V', '6 A', '40 V'), strict=True):
        assert v[f'b{sufijo}'] - v[f'c{sufijo}'] == pytest.approx(r[f'vx por {fuente} [V]'])


# --- Sección 4.4: transformación de fuente frente al circuito original ---


def test_4_20_a_4_32_spice(spice, tmp_path):
    r20 = s.problema_4_20()
    v = correr(
        spice,
        tmp_path,
        'seccion_4_4',
        [
            'I20a 0 t20 3', 'R20a t20 0 10', 'R20b t20 p20 20', 'V20a p20 0 12', 'R20c t20 q20 40', 'V20b q20 0 16',
            'RL20 t20 0 5',
            'V21 a21 0 12', 'R21a a21 b21 6', 'R21b b21 0 3', 'I21 0 b21 2',
            'I22 t22 0 2', 'R22a t22 0 5', 'R22b t22 m22 5', 'R22c m22 0 4', 'R22d m22 r22 10', 'V22 r22 0 20',
            'I23 0 l23 3', 'R23a l23 0 10', 'R23b l23 m23 8', 'R23c m23 0 6', 'R23d m23 r23 3', 'V23 r23 0 15',
            'V24 a24 0 40', 'R24a a24 b24 8', 'R24b b24 c24 10', 'I24 b24 c24 3', 'R24c c24 0 10',
            'G24 0 c24 a24 b24 2',
            'I25a tl25 bl25 3', 'R25a tl25 bl25 4', 'I25b tl25 tr25 2', 'R25b tl25 tr25 9', 'R25c tr25 0 5',
            'I25c tr25 0 6', 'R25d bl25 x25 2', 'V25 x25 0 30',
            'I26a 0 l26 6', 'R26a l26 0 2', 'R26b l26 m26 5', 'I26b l26 m26 3', 'R26c m26 r26 4', 'V26 r26 0 20',
            'V27a p27 0 50', 'R27a p27 a27 10', 'R27b a27 0 40', 'R27c a27 b27 12', 'I27 0 b27 8', 'R27d b27 q27 20',
            'V27b q27 0 40',
            'V28 p28 0 8', 'R28a p28 a28 1', 'R28b a28 b28 4', 'R28c b28 0 3', f'G28 b28 0 a28 b28 {1 / 3!r}',
            'I29 0 t29 3m', 'R29a t29 r29 4k', 'R29b t29 m29 2k', 'E29 r29 m29 r29 0 3', 'R29c r29 0 1k',
            'V30 a30 0 12', 'Vi30 a30 k30 0', 'R30a k30 b30 24', 'R30b b30 0 30', 'R30c b30 c30 60', 'R30d c30 0 10',
            'F30 0 c30 Vi30 0.7',
            'V31 a31 0 12', 'R31a a31 b31 3', 'R31b b31 0 8', 'R31c b31 c31 6', 'E31 c31 0 a31 b31 2',
            'V32 a32 0 60', 'Vi32 a32 k32 0', 'R32a k32 b32 15', 'R32b b32 0 50', 'R32c b32 c32 10',
            'F32 b32 c32 Vi32 0.5', 'R32d c32 0 40',
        ],
    )  # fmt: skip
    # 4.20: la fuente reducida da la misma tensión sobre una carga de 5 Ω que el circuito original
    assert v['t20'] == pytest.approx(r20['Vs [V]'] * 5 / (r20['R [Ω]'] + 5))
    r = s.problema_4_21()
    assert v['b21'] == pytest.approx(r['vo [V]']) and -v['v21#branch'] == pytest.approx(r['io [A]'])
    assert v['m22'] / 4 == pytest.approx(s.problema_4_22()['i [A]'])
    r = s.problema_4_23()
    i8 = (v['l23'] - v['m23']) / 8
    assert i8 == pytest.approx(r['i 8 Ω [A]']) and 8 * i8**2 == pytest.approx(r['p 8 Ω [W]'])
    r = s.problema_4_24()
    assert v['a24'] - v['b24'] == pytest.approx(r['Vx [V]']) and v['c24'] == pytest.approx(r['v 10 Ω vertical [V]'])
    assert v['bl25'] - v['x25'] == pytest.approx(s.problema_4_25()['vo [V]'])
    assert (v['m26'] - v['r26']) / 4 == pytest.approx(s.problema_4_26()['io [A]'])
    assert v['a27'] - v['b27'] == pytest.approx(s.problema_4_27()['vx [V]'])
    assert (v['a28'] - v['b28']) / 4 == pytest.approx(s.problema_4_28()['Io [A]'])
    assert v['r29'] == pytest.approx(s.problema_4_29()['vo [V]'])
    assert v['vi30#branch'] == pytest.approx(s.problema_4_30()['ix [A]'])
    assert v['a31'] - v['b31'] == pytest.approx(s.problema_4_31()['vx [V]'])
    assert v['vi32#branch'] == pytest.approx(s.problema_4_32()['ix [A]'])


def test_4_20_equivalente_con_otra_carga():
    """La fuente reducida y el circuito original entregan la misma corriente a cualquier carga."""
    r = s.problema_4_20()
    for carga in (1.0, 7.0, 100.0):
        elementos = [('I', '0', 't', 3.0), ('R', 't', '0', 10.0), ('R', 't', 'p', 20.0), ('V', 'p', '0', 12.0),
                     ('R', 't', 'q', 40.0), ('V', 'q', '0', 16.0), ('R', 't', '0', carga)]  # fmt: skip
        assert s._nodal(elementos)['t'] == pytest.approx(r['Vs [V]'] * carga / (r['R [Ω]'] + carga))


# --- Secciones 4.5 y 4.6: equivalentes por simulación ---

CASOS_THEVENIN = {
    '33a': (['V1{s} p{s} 0 20', 'R1{s} p{s} t{s} 10', 'R2{s} t{s} 0 40'], 't', '0'),
    '33b': (['I1{s} 0 t{s} 2', 'R1{s} t{s} 0 30', 'R2{s} t{s} s{s} 60', 'V1{s} s{s} 0 30'], 't', '0'),
    '34': (['V1{s} p{s} 0 40', 'R1{s} p{s} m{s} 10', 'R2{s} m{s} 0 40', 'R3{s} m{s} a{s} 20', 'I1{s} m{s} a{s} 3'],
           'a', '0'),
    '35': (['V1{s} a{s} 0 12', 'R1{s} a{s} b{s} 6', 'R2{s} b{s} 0 3', 'R3{s} c{s} 0 12', 'R4{s} c{s} d{s} 4',
            'V2{s} d{s} 0 19', 'I1{s} c{s} b{s} 2'], 'b', 'c'),
    '36': (['V1{s} p{s} 0 50', 'R1{s} t{s} p{s} 10', 'R2{s} t{s} 0 40', 'V2{s} q{s} 0 30'], 't', 'q'),
    '37': (['V1{s} p{s} 0 120', 'R1{s} p{s} m{s} 20', 'R2{s} m{s} a{s} 40', 'I1{s} a{s} m{s} 2',
            'R3{s} a{s} 0 12'], 'a', '0'),
    '38': (['I1{s} 0 l{s} 3', 'R1{s} l{s} 0 16', 'R2{s} l{s} m{s} 4', 'R3{s} m{s} q{s} 5', 'V1{s} q{s} 0 12',
            'R4{s} m{s} r{s} 1'], 'r', '0'),
    '39': (['I1{s} a{s} l{s} 3', 'R1{s} l{s} m{s} 10', 'R2{s} l{s} p{s} 10', 'V1{s} p{s} 0 24', 'R3{s} m{s} 0 5',
            'R4{s} m{s} a{s} 16'], 'a', '0'),
    '40': (['V1{s} l{s} 0 70', 'R1{s} l{s} a{s} 10k', 'R2{s} a{s} r{s} 20k', 'E1{s} r{s} 0 l{s} a{s} 4'], 'a', '0'),
    '41': (['I1{s} 0 l{s} 1', 'R1{s} l{s} 0 6', 'V1{s} x{s} l{s} 14', 'R2{s} x{s} a{s} 14', 'I2{s} a{s} 0 3',
            'R3{s} a{s} 0 5'], 'a', '0'),
    '42': (['R1{s} a{s} p{s} 10', 'V1{s} p{s} 0 30', 'R2{s} a{s} m{s} 10', 'I1{s} 0 m{s} 5', 'R3{s} m{s} 0 10',
            'R4{s} m{s} b{s} 20', 'R5{s} m{s} q{s} 20', 'V2{s} b{s} q{s} 20', 'R6{s} b{s} 0 10'], 'a', 'b'),
    '43': (['V1{s} p{s} 0 20', 'R1{s} p{s} a{s} 10', 'R2{s} a{s} 0 10', 'R3{s} b{s} 0 5', 'I1{s} 0 b{s} 2'],
           'a', 'b'),
    '44ab': (['V1{s} p{s} n{s} 24', 'R1{s} p{s} m{s} 3', 'R2{s} m{s} a{s} 1', 'R3{s} m{s} b{s} 4', 'R4{s} b{s} 0 5',
              'I1{s} 0 b{s} 2', 'R5{s} n{s} 0 2'], 'a', 'b'),
    '44bc': (['V1{s} p{s} n{s} 24', 'R1{s} p{s} m{s} 3', 'R2{s} m{s} a{s} 1', 'R3{s} m{s} b{s} 4', 'R4{s} b{s} 0 5',
              'I1{s} 0 b{s} 2', 'R5{s} n{s} 0 2'], 'b', '0'),
    '45': (['I1{s} 0 t{s} 4', 'R1{s} t{s} 0 6', 'R2{s} t{s} a{s} 6', 'R3{s} a{s} 0 4'], 'a', '0'),
    '46': (['I1{s} 0 t{s} 4', 'R1{s} t{s} 0 10', 'R2{s} t{s} a{s} 10', 'R3{s} a{s} 0 20'], 'a', '0'),
    '47': (['V1{s} p{s} 0 30', 'R1{s} p{s} a{s} 12', 'R2{s} a{s} 0 60', 'G1{s} a{s} 0 a{s} 0 2'], 'a', '0'),
    '48': (['I1{s} 0 t{s} 2', 'Vi{s} t{s} k{s} 0', 'R1{s} k{s} 0 4', 'H1{s} t{s} x{s} Vi{s} 10',
            'R2{s} x{s} a{s} 2'], 'a', '0'),
    '50': (['I1{s} 0 l{s} 2', 'R1{s} l{s} 0 4', 'R2{s} l{s} x{s} 6', 'V1{s} x{s} a{s} 12'], 'a', '0'),
    '51ab': (['V1{s} p{s} 0 120', 'R1{s} p{s} a{s} 6', 'R2{s} a{s} 0 3', 'R3{s} a{s} b{s} 4', 'I1{s} 0 b{s} 6',
              'R4{s} b{s} 0 2'], 'a', 'b'),
    '51cd': (['V1{s} p{s} 0 120', 'R1{s} p{s} a{s} 6', 'R2{s} a{s} 0 3', 'R3{s} a{s} b{s} 4', 'I1{s} 0 b{s} 6',
              'R4{s} b{s} 0 2'], 'b', '0'),
    '52': (['V1{s} p{s} 0 6', 'R1{s} p{s} q{s} 3k', 'Vi{s} q{s} 0 0', 'F1{s} a{s} 0 Vi{s} 20', 'R2{s} a{s} 0 2k'],
           'a', '0'),
    '53': (['V1{s} p{s} 0 18', 'R1{s} p{s} m{s} 6', 'R2{s} m{s} 0 3', 'R3{s} m{s} a{s} 2',
            'G1{s} a{s} m{s} m{s} 0 0.25'], 'a', '0'),
    '54': (['V1{s} p{s} 0 3', 'Vi{s} p{s} k{s} 0', 'R1{s} k{s} q{s} 1k', 'E1{s} q{s} 0 a{s} 0 2',
            'F1{s} a{s} 0 Vi{s} 40', 'R2{s} a{s} 0 50'], 'a', '0'),
    '55': (['V1{s} p{s} 0 2', 'Vi{s} p{s} k{s} 0', 'R1{s} k{s} q{s} 8k', 'E1{s} q{s} 0 a{s} 0 0.001',
            'F1{s} a{s} 0 Vi{s} 80', 'R2{s} a{s} 0 50k'], 'a', '0'),
    '56': (['V1{s} p{s} 0 36', 'R1{s} p{s} m{s} 12k', 'R2{s} m{s} 0 24k', 'R3{s} m{s} n{s} 2k', 'I1{s} n{s} 0 3m',
            'R4{s} n{s} r{s} 10k'], 'r', '0'),
    '57': (['V1{s} p{s} 0 50', 'R1{s} p{s} m{s} 3', 'R2{s} m{s} 0 6', 'R3{s} m{s} a{s} 2',
            'G1{s} 0 a{s} m{s} 0 0.5', 'R4{s} a{s} 0 10'], 'a', '0'),
    '59': (['I1{s} 0 t{s} 8', 'R1{s} t{s} a{s} 10', 'R2{s} a{s} 0 50', 'R3{s} t{s} b{s} 20', 'R4{s} b{s} 0 40'],
           'a', 'b'),
    '60': (['I1{s} a{s} 0 2', 'V1{s} a{s} n{s} 18', 'R1{s} n{s} m{s} 4', 'I2{s} m{s} n{s} 3', 'R2{s} m{s} 0 6',
            'V2{s} a{s} q{s} 10', 'R3{s} q{s} 0 5'], 'a', '0'),
    '61': (['V1{s} t{s} p{s} 12', 'R1{s} p{s} 0 2', 'R2{s} t{s} a{s} 2', 'R3{s} t{s} m{s} 6', 'R4{s} a{s} m{s} 6',
            'R5{s} m{s} q{s} 6', 'V2{s} 0 q{s} 12', 'V3{s} a{s} r{s} 12', 'R6{s} r{s} 0 2'], 'a', '0'),
    '62': (['F1{s} m{s} a{s} Vi{s} 0.1', 'R1{s} a{s} m{s} 10', 'Vi{s} m{s} k{s} 0', 'R2{s} k{s} 0 20',
            'R3{s} m{s} q{s} 40', 'E1{s} q{s} 0 a{s} m{s} 2'], 'a', '0'),
    '63': (['R1{s} t{s} 0 20', 'R2{s} t{s} a{s} 10', 'G1{s} 0 a{s} t{s} 0 0.5'], 'a', '0'),
    '64': (['Vi{s} m{s} k{s} 0', 'R2{s} k{s} 0 2', 'H1{s} l{s} 0 Vi{s} 10', 'R1{s} l{s} m{s} 4',
            'R3{s} m{s} a{s} 1'], 'a', '0'),
    '65': (['V1{s} p{s} 0 32', 'R1{s} p{s} m{s} 4', 'R2{s} m{s} 0 12', 'R3{s} m{s} a{s} 2'], 'a', '0'),
}  # fmt: skip


def comparar(r, voc, rth, prefijo='', escala_r=1.0, unidad_r='Ω', unidad_i='A', escala_i=1.0):
    """Compara las claves VTh/RTh/IN/RN presentes en el resultado r con los valores simulados."""
    claves = {
        f'{prefijo}VTh [V]': voc,
        f'{prefijo}RTh [{unidad_r}]': rth * escala_r,
        f'{prefijo}RN [{unidad_r}]': rth * escala_r,
        f'{prefijo}IN [{unidad_i}]': voc / rth * escala_i,
    }
    presentes = [k for k in claves if k in r]
    assert presentes
    for k in presentes:
        assert r[k] == pytest.approx(claves[k], rel=1e-6, abs=1e-9), k


def test_4_33_a_4_65_spice(spice, tmp_path):
    e = equivalentes_spice(spice, tmp_path, 'secciones_4_5_y_4_6', CASOS_THEVENIN)
    r = s.problema_4_33()
    comparar(r, *e['33a'][::2], 'a) ')
    comparar(r, *e['33b'][::2], 'b) ')
    for n in (34, 37, 39, 41, 42, 45, 46, 47, 48, 53, 54, 57, 59, 60, 61, 62, 63, 64):
        comparar(getattr(s, f'problema_4_{n}')(), *e[str(n)][::2])
    comparar(s.problema_4_49(), *e['34'][::2])
    comparar(s.problema_4_40(), *e['40'][::2], escala_r=1e-3, unidad_r='kΩ')
    comparar(s.problema_4_52(), *e['52'][::2], escala_r=1e-3, unidad_r='kΩ')
    comparar(s.problema_4_55(), *e['55'][::2], escala_r=1e-3, unidad_r='kΩ', unidad_i='mA', escala_i=1e3)
    comparar(s.problema_4_56(), *e['56'][::2], escala_r=1e-3, unidad_r='kΩ', unidad_i='mA', escala_i=1e3)
    for n in (35, 36, 38, 43, 50, 65):
        comparar(getattr(s, f'problema_4_{n}')(), *e[str(n)][::2])
    r = s.problema_4_44()
    comparar(r, *e['44ab'][::2], 'a) ')
    comparar(r, *e['44bc'][::2], 'b) ')
    r = s.problema_4_51()
    comparar(r, *e['51ab'][::2], 'a) ')
    comparar(r, *e['51cd'][::2], 'b) ')
    # la corriente de cortocircuito simulada es la IN de Norton
    assert e['37'][1] == pytest.approx(s.problema_4_37()['IN [A]'])
    assert e['45'][1] == pytest.approx(s.problema_4_45()['IN [A]'])


def test_4_35_a_4_56_cargas_spice(spice, tmp_path):
    """Las magnitudes que se obtienen con un equivalente, simuladas en el circuito completo con su carga."""
    v = correr(
        spice,
        tmp_path,
        'cargas_4_5',
        [
            'R36c t36 p36 10', 'V36b p36 0 50', 'R36a t36 0 40', 'R36b t36 q36 12', 'V36c q36 0 30',
            'I38 0 l38 3', 'R38a l38 0 16', 'R38b l38 m38 4', 'R38c m38 q38 5', 'V38 q38 0 12', 'R38d m38 r38 1',
            'R38e r38 0 10',
            'V43 p43 0 20', 'R43a p43 a43 10', 'R43b a43 0 10', 'R43c a43 b43 6', 'R43d b43 0 5', 'I43 0 b43 2',
            'I50a 0 l50 2', 'R50a l50 0 4', 'R50b l50 x50 6', 'V50 x50 a50 12', 'R50c a50 0 5', 'I50b 0 a50 4',
            'V56 p56 0 36', 'R56a p56 m56 12k', 'R56b m56 0 24k', 'R56c m56 n56 2k', 'I56 n56 0 3m',
            'R56d n56 r56 10k', 'R56e r56 0 1k',
            'V65 p65 0 32', 'R65a p65 m65 4', 'R65b m65 0 12', 'R65c m65 a65 2', 'I65 a65 0 1.5',
        ],
    )  # fmt: skip
    # 4.36 con la rama del 10 Ω escrita al revés (fuente arriba): misma topología, otra transcripción
    assert (v['t36'] - v['q36']) / 12 == pytest.approx(s.problema_4_36()['i [A]'])
    assert v['r38'] == pytest.approx(s.problema_4_38()['Vo [V]'])
    assert (v['b43'] - v['a43']) / 6 == pytest.approx(s.problema_4_43()['ix [A]'], abs=1e-12)
    assert v['a50'] / 5 == pytest.approx(s.problema_4_50()['i [A]'])
    assert v['r56'] == pytest.approx(s.problema_4_56()['Vo [V]'])
    r = s.problema_4_65()
    assert v['a65'] == pytest.approx(r['VTh [V]'] - r['RTh [Ω]'] * 1.5)  # Vo = VTh − RTh·Io con Io = 1.5 A


def test_4_58_resistencia_infinita(spice, tmp_path):
    for vs, v_prueba in ((0.0, 1.0), (0.0, -7.0), (2.0, 3.0)):
        i0 = s.corriente_4_58(0.0, vs, 1e3, 2e3, 100.0)
        assert s.corriente_4_58(v_prueba, vs, 1e3, 2e3, 100.0) == pytest.approx(i0)  # no depende de la tensión
    v = correr(
        spice,
        tmp_path,
        'transistor_4_58',
        ['V58 p58 0 0', 'Vb58 p58 k58 0', 'R58a k58 m58 1k', 'R58b m58 0 2k', 'F58 o58 m58 Vb58 100',
         'Vt58 o58 0 5'],
    )  # fmt: skip
    assert v['vt58#branch'] == pytest.approx(0.0, abs=1e-12)


# --- Sección 4.8: máxima transferencia de potencia ---

CASOS_POTENCIA = {
    '66': (['V1{s} p{s} 0 20', 'R1{s} p{s} m{s} 3', 'R2{s} m{s} x{s} 2', 'V2{s} n{s} x{s} 10', 'R3{s} n{s} 0 5',
            'I1{s} n{s} 0 6'], 'm', 'n'),
    '67': (['V1{s} l{s} 0 40', 'R1{s} l{s} t{s} 80', 'R2{s} t{s} 0 20', 'R3{s} l{s} b{s} 10', 'R4{s} b{s} 0 90'],
           't', 'b'),
    '69': (['V1{s} p{s} 0 100', 'R1{s} p{s} m{s} 10k', 'R2{s} m{s} 0 40k', 'R3{s} m{s} n{s} 22k',
            'G1{s} 0 n{s} m{s} 0 0.003', 'R4{s} n{s} 0 30k'], 'n', '0'),
    '70': (['V1{s} p{s} 0 4', 'R1{s} p{s} m{s} 5', 'R2{s} m{s} 0 15', 'R3{s} m{s} r{s} 5',
            'G1{s} m{s} r{s} 0 s{s} 3', 'R4{s} 0 s{s} 6'], 'r', 's'),
    '71': (['V1{s} p{s} 0 8', 'R1{s} p{s} m{s} 3k', 'R2{s} m{s} 0 1k', 'E1{s} 0 q{s} m{s} 0 120',
            'R3{s} q{s} a{s} 10k', 'R4{s} a{s} 0 40k'], 'a', '0'),
    '72': (['I1{s} 0 l{s} 4', 'R1{s} l{s} 0 2', 'R2{s} l{s} m{s} 4', 'R3{s} m{s} a{s} 6', 'I2{s} m{s} a{s} 2',
            'V1{s} 0 b{s} 20'], 'a', 'b'),
    '73': (['V1{s} t{s} 0 60', 'R1{s} l{s} t{s} 10', 'R2{s} t{s} n{s} 25', 'R3{s} l{s} 0 20', 'R4{s} 0 n{s} 5'],
           'l', 'n'),
    '74': (['V1{s} t{s} 0 10', 'R1{s} t{s} l{s} 1', 'R2{s} l{s} 0 2', 'R3{s} t{s} n{s} 3', 'R4{s} n{s} 0 4'],
           'l', 'n'),
    '75': (['V1{s} x{s} 0 1', 'R1{s} x{s} n{s} 1k', 'V2{s} y{s} 0 2', 'R2{s} y{s} n{s} 1k', 'V3{s} z{s} 0 3',
            'R3{s} z{s} n{s} 1k'], 'n', '0'),
}  # fmt: skip


def potencia_en_carga(voc, rth, carga):
    return voc**2 * carga / (rth + carga) ** 2


def test_4_66_a_4_75_spice(spice, tmp_path):
    e = equivalentes_spice(spice, tmp_path, 'seccion_4_8', CASOS_POTENCIA)
    for n in (66, 70, 73):
        voc, _, rth = e[str(n)]
        r = getattr(s, f'problema_4_{n}')()
        assert r['R [Ω]'] == pytest.approx(rth) and r['VTh [V]'] == pytest.approx(voc)
        # la potencia con R = RTh es la máxima: menor con cargas un 10 % distintas
        assert r['p máx [W]'] == pytest.approx(potencia_en_carga(voc, rth, rth))
        assert potencia_en_carga(voc, rth, 0.9 * rth) < r['p máx [W]'] > potencia_en_carga(voc, rth, 1.1 * rth)
    voc, _, rth = e['67']
    r = s.problema_4_67()
    assert r['a) R [Ω]'] == pytest.approx(rth) and r['b) p máx [W]'] == pytest.approx(potencia_en_carga(voc, rth, rth))
    voc, _, rth = e['69']
    r = s.problema_4_69()
    assert r['VTh [V]'] == pytest.approx(voc) and r['RTh [kΩ]'] == pytest.approx(rth * 1e-3) and rth < 0
    assert potencia_en_carga(voc, rth, 0.999 * abs(rth)) > 1e3 * r['p formal VTh²/(4∣RTh∣) [W]']  # sin máximo
    voc, _, rth = e['71']
    r = s.problema_4_71()
    assert r['R [kΩ]'] == pytest.approx(rth * 1e-3) and r['p máx [W]'] == pytest.approx(voc**2 / (4 * rth))
    voc, _, rth = e['72']
    r = s.problema_4_72()
    assert r['a) VTh [V]'] == pytest.approx(voc) and r['a) RTh [Ω]'] == pytest.approx(rth)
    assert r['b) i con 8 Ω [A]'] == pytest.approx(voc / (rth + 8)) and r['c) RL [Ω]'] == pytest.approx(rth)
    assert r['d) p máx [W]'] == pytest.approx(potencia_en_carga(voc, rth, rth))
    voc, _, rth = e['74']
    assert s.thevenin_4_74(10, 1, 2, 3, 4) == pytest.approx((voc, rth))
    voc, _, rth = e['75']
    assert s.problema_4_75()['R [kΩ]'] == pytest.approx(1.0)
    assert potencia_en_carga(voc, rth, rth) == pytest.approx(3e-3)


def test_4_68_la_potencia_baja_con_r():
    p = [s.potencia_10_ohm_4_68(r) for r in np.linspace(0.0, 200.0, 401)]
    assert max(p) == pytest.approx(s.problema_4_68()['p máx 10 Ω [W]']) == pytest.approx(p[0])
    assert s.potencia_10_ohm_4_68(1e9) < p[0]


# --- Sección 4.9: las netlists de PSpice, en ngspice ---


def equivalente_cir(spice, nombre, a_o, b_o, corto, a_p=None):
    """voc y RTh = voc/isc de una netlist del directorio (copia abierta «o» y fuente de corto dada)."""
    v = spice(AQUI / nombre)
    voc = v[a_o] - (v[b_o] if b_o else 0.0)
    return voc, voc / v[f'{corto}#branch']


def test_4_76_a_4_81_netlists(spice):
    voc, rth = equivalente_cir(spice, 'problema-4-76.cir', 'ao', None, 'vcorto')
    r = s.problema_4_76()
    assert (r['VTh [V]'], r['RTh [Ω]']) == pytest.approx((voc, rth))
    v = spice(AQUI / 'problema-4-77.cir')
    r = s.problema_4_77()
    vab, vbc = v['ao'] - v['bo'], v['bo']
    assert r['a) VTh [V]'] == pytest.approx(vab) and r['a) RTh [Ω]'] == pytest.approx(vab / v['vcab#branch'])
    assert r['b) VTh [V]'] == pytest.approx(vbc) and r['b) RTh [Ω]'] == pytest.approx(vbc / v['vcbc#branch'])
    voc, rth = equivalente_cir(spice, 'problema-4-78.cir', 'ao', None, 'vcorto')
    r = s.problema_4_78()
    assert (r['VTh [V]'], r['RTh [kΩ]']) == pytest.approx((voc, rth * 1e-3))
    for n, b in ((79, None), (80, 'bo'), (81, None)):
        voc, rth = equivalente_cir(spice, f'problema-4-{n}.cir', 'ao', b, 'vcorto')
        r = getattr(s, f'problema_4_{n}')()
        assert (r['VTh [V]'], r['RTh [Ω]']) == pytest.approx((voc, rth))


# --- Sección 4.10: aplicaciones ---


def test_4_82_a_4_87_mediciones():
    r = s.problema_4_82()
    assert r['p [W]'] == pytest.approx(2 * (12 / (12 / 20 + 2)) ** 2)
    r = s.problema_4_83()
    assert r['VTh [V]'] / r['RTh [Ω]'] == pytest.approx(1.5)
    r = s.problema_4_84()
    assert r['VTh [V]'] * 4 / (4 + r['RTh [Ω]']) == pytest.approx(10.8)
    r = s.problema_4_85()
    vth, rth = r['a) VTh [V]'], r['a) RTh [kΩ]']
    for carga, medida in ((10, 6), (30, 12), (20, r['b) Vab con 20 kΩ [V]'])):
        assert vth * carga / (carga + rth) == pytest.approx(medida)
    r = s.problema_4_86()
    for carga, tension, corriente in ((8, 8, 1.0), (14, 10.5, 0.75)):
        i = r['VTh [V]'] / (r['RTh [Ω]'] + carga)
        assert i == pytest.approx(corriente) and i * carga == pytest.approx(tension)
    assert r['VTh [V]'] / (r['RTh [Ω]'] + 2) == pytest.approx(1.5)  # la corriente de la fila de 2 Ω
    r = s.problema_4_87()
    i_s, rs = r['a) Is [mA]'], r['a) Rs [kΩ]'] * 1e3
    for rm, lectura in ((20, 9.975), (2020, 9.876), (4020, r['b) lectura con 4 kΩ [mA]'])):
        assert i_s * rs / (rs + rm) == pytest.approx(lectura)


def test_4_88_a_4_98_spice(spice, tmp_path):
    r92 = s.problema_4_92()
    v = correr(
        spice,
        tmp_path,
        'seccion_4_10',
        [
            # 4.88 con el amperímetro de 500 Ω y sin él
            'R88a a88 l88 30k', 'I88 l88 a88 4m', 'R88b a88 x88 2k', 'Ri88 x88 b88 500', 'R88c b88 0 20k',
            'R88d b88 r88 5k', 'V88 r88 0 60', 'R88e l88 0 10k',
            'R88f a88z l88z 30k', 'I88z l88z a88z 4m', 'R88g a88z b88z 2k', 'R88h b88z 0 20k', 'R88i b88z r88z 5k',
            'V88z r88z 0 60', 'R88j l88z 0 10k',
            # 4.89 el amperímetro en la diagonal L–N y, después, en la diagonal T–B con la fuente en L–N
            'V89 t89 0 12', 'R89a t89 l89 10k', 'R89b t89 n89 20k', 'R89c l89 0 12k', 'R89d n89 0 15k',
            'Vam89 l89 n89 0',
            'Vam89y t89y 0 0', 'R89e t89y l89y 10k', 'R89f t89y n89y 20k', 'R89g l89y 0 12k', 'R89h n89y 0 15k',
            'V89y l89y n89y 12',
            # 4.90 en equilibrio: el galvanómetro (fuente de 0 V) no lleva corriente
            'V90 s90 0 10', 'Rs90 s90 t90 1k', 'R90a t90 l90 2k', 'R90b t90 n90 4k',
            f'Rp90 l90 0 {s.problema_4_90()["R del cursor [Ω]"]!r}', 'Rx90 n90 0 42.6', 'Vg90 l90 n90 0',
            # 4.91 extremos de los rangos: R1 T–L, cursor L–0, R3 T–N, Rx N–0
            'V91 t91 0 5', 'R91a t91 l91 1k', 'R91b l91 0 50', 'R91c t91 n91 200', 'R91d n91 0 10', 'Vg91 l91 n91 0',
            'V91b t91b 0 5', 'R91e t91b l91b 1k', 'R91f l91b 0 50', 'R91g t91b n91b 2k', 'R91h n91b 0 100',
            'Vg91b l91b n91b 0',
            # 4.92 equilibrio con 10 kΩ y carga óptima con 18 kΩ
            'V92 s92 0 220', 'R92a s92 t92 2k', 'R92b t92 a92 3k', 'R92c t92 b92 6k', 'R92d a92 0 5k',
            'R92e b92 0 10k',
            'V92y s92y 0 220', 'R92f s92y t92y 2k', 'R92g t92y a92y 3k', 'R92h t92y b92y 6k', 'R92i a92y 0 5k',
            'R92j b92y 0 18k', f'RL92 a92y b92y {r92["R [kΩ]"] * 1e3!r}',
            # 4.93 con vs = 2 V, Rs = 1 kΩ, Ro = 100 Ω, β = 50
            'V93 p93 0 2', 'Vx93 p93 k93 0', 'R93a k93 m93 1k', 'R93b m93 0 100', 'F93 0 m93 Vx93 50',
            # 4.94 atenuador cargado con 50 Ω
            'V94 g94 0 12', 'R94a g94 x94 100', f'R94b x94 o94 {s.problema_4_94()["a) Rs [Ω]"]!r}',
            f'R94c o94 0 {s.problema_4_94()["a) Rp [Ω]"]!r}', 'R94d o94 0 50',
            # 4.96 con la carga de la parte a)
            'V96 n496 0 9', 'R96a n396 a96 10', 'R96b a96 c96 60', 'R96c c96 n296 10', 'R96d a96 d96 8',
            'R96e c96 0 8', 'R96f n496 d96 10', 'R96g d96 0 40', f'RL96 n396 n296 {s.problema_4_96()["a) R [Ω]"]!r}',
            # 4.98 puente del problema de práctica 4.18
            'V98 l98 n98 16', 'R98a t98 l98 20', 'R98b t98 n98 30', 'R98c l98 b98 60', 'R98d b98 n98 40',
            'R98e t98 b98 14', 'Vtierra98 n98 0 0',
        ],
    )  # fmt: skip
    r = s.problema_4_88()
    assert (v['x88'] - v['b88']) / 500 * 1e3 == pytest.approx(r['a) Io con 500 Ω [mA]'])
    assert (v['a88z'] - v['b88z']) / 2e3 * 1e3 == pytest.approx(r['b) Io con 0 Ω [mA]'])
    r = s.problema_4_89()
    assert abs(v['vam89#branch']) * 1e6 == pytest.approx(r['a) lectura [µA]'])
    assert abs(v['vam89y#branch']) * 1e6 == pytest.approx(r['b) lectura [µA]'])
    assert v['vg90#branch'] == pytest.approx(0.0, abs=1e-12)
    assert v['vg91#branch'] == pytest.approx(0.0, abs=1e-12) and v['vg91b#branch'] == pytest.approx(0.0, abs=1e-12)
    r = s.problema_4_91()
    assert 50 * r['a) R3 [Ω]'] / r['a) R1 [Ω]'] == pytest.approx(10)
    assert 50 * r['b) R3 [Ω]'] / r['b) R1 [Ω]'] == pytest.approx(100)
    assert r92['equilibrado'] == 'sí' and v['a92'] == pytest.approx(v['b92'])
    p92 = (v['a92y'] - v['b92y']) ** 2 / (r92['R [kΩ]'] * 1e3)
    assert p92 * 1e3 == pytest.approx(r92['p máx [mW]'])
    assert v['vx93#branch'] == pytest.approx(s.ix_4_93(2.0, 1e3, 100.0, 50.0))
    assert v['o94'] / 50 * 1e3 == pytest.approx(s.problema_4_94()['b) i con 50 Ω [mA]'])
    assert v['n396'] - v['n296'] == pytest.approx(1.8)
    r = s.problema_4_98()
    assert abs(v['b98'] - v['n98']) / 40 == pytest.approx(r['i 40 Ω [A]'])
    assert (v['b98'] - v['n98']) ** 2 / 40 == pytest.approx(r['p 40 Ω [W]'])


def test_4_92_4_96_cargas_optimas():
    """Con R = RTh la potencia supera a la de cargas vecinas; la corriente de 4.96 es máxima con R = 0."""
    vth, rth = s._thevenin(s.circuito_4_92(18e3), 'a', 'b')
    r = s.problema_4_92()
    assert r['R [kΩ]'] * 1e3 == pytest.approx(rth)
    assert potencia_en_carga(vth, rth, rth) > max(potencia_en_carga(vth, rth, k * rth) for k in (0.8, 1.25))
    r = s.problema_4_96()
    corrientes = [r['VTh [V]'] / (r['RTh [Ω]'] + carga) for carga in (0.0, 1.0, 10.0)]
    assert corrientes[0] == pytest.approx(r['b) i máx [A]']) and corrientes == sorted(corrientes, reverse=True)


def test_4_94_y_4_95_especificaciones():
    r = s.problema_4_94()
    rs, rp = r['a) Rs [Ω]'], r['a) Rp [Ω]']
    assert rp / (100 + rs + rp) == pytest.approx(0.125)  # Vo/Vg sin carga
    assert 1 / (1 / rp + 1 / (100 + rs)) == pytest.approx(100)  # resistencia de salida
    r = s.problema_4_95()
    vth, rth = r['VTh [V]'], r['RTh [kΩ]'] * 1e3
    for rm, lectura in ((20e3 * 10, 4), (20e3 * 50, 5)):
        assert vth * rm / (rm + rth) == pytest.approx(lectura)
    r = s.problema_4_97()
    assert r['VTh [V]'] == pytest.approx(12 * 4 / 10) and r['RTh [kΩ]'] == pytest.approx(2.4)
