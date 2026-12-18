"""Pruebas de las soluciones del capítulo 2: completitud y una comprobación independiente por problema.

Las comprobaciones siguen otro camino que la solución: LCK y LTK en nodos y lazos que la solución no usó, balances de
potencia, rangos de matrices de incidencia para los grafos y ngspice para los circuitos. Las netlists de ngspice
copian la topología de cada figura (nodos con el número del problema como sufijo) y se agrupan por sección para
correr pocas simulaciones.
"""

import inspect
import itertools
import math
import re

import numpy as np
import pytest
import soluciones_cap02 as s


def par(*r):
    return 1.0 / sum(1.0 / x for x in r)


def correr(spice, tmp_path, nombre, lineas):
    """Corre en ngspice el circuito de las líneas dadas, con análisis .op, y devuelve sus valores."""
    ruta = tmp_path / f'{nombre}.cir'
    ruta.write_text('\n'.join([nombre, *lineas, '.op', '.end', '']), encoding='utf-8')
    return spice(ruta)


def ramas_a_netlist(ramas, sufijo, tierra='0'):
    """Líneas R de una lista de ramas (n1, n2, R); el nodo tierra pasa a ser la referencia de ngspice."""
    nodo = lambda n: '0' if n in ('0', tierra) else f'{n}{sufijo}'.lower()  # noqa: E731
    return [f'R{k}{sufijo} {nodo(a)} {nodo(b)} {r!r}' for k, (a, b, r) in enumerate(ramas)]


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_2_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 84))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_2_{n}')()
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


# --- Sección 2.2 ---


def test_2_1_a_2_4_ley_de_ohm():
    assert s.problema_2_1()['i [mA]'] * 1e-3 * 5e3 == pytest.approx(16.0)
    r = s.problema_2_2()['R [Ω]']
    assert (60.0 / 120.0) ** 2 * r == pytest.approx(60.0)  # p = I²R con I = p/v
    radio = s.problema_2_3()['r [cm]'] / 100
    assert 6.4e2 * 0.04 / (math.pi * radio**2) == pytest.approx(240.0)
    r4 = s.problema_2_4()
    assert r4['a) i [mA]'] * 1e-3 * 100 == pytest.approx(3.0)
    assert r4['b) i [mA]'] * 1e-3 * 150 == pytest.approx(3.0)


# --- Sección 2.3: rangos de la matriz de incidencia ---


def lazos_por_incidencia(ramas):
    nodos = sorted({n for rama in ramas for n in rama}, key=str)
    A = np.zeros((len(nodos), len(ramas)))
    for k, (a, b) in enumerate(ramas):
        A[nodos.index(a), k] = 1
        A[nodos.index(b), k] = -1
    return len(nodos), len(ramas), len(ramas) - np.linalg.matrix_rank(A)


def test_2_5_incidencia_y_caras():
    r = s.problema_2_5()
    n, b, lazos = lazos_por_incidencia(s.RAMAS_2_5)
    assert (r['nodos'], r['ramas'], r['lazos independientes']) == (n, b, lazos) == (9, 15, 7)
    # caras del dibujo: 2 triángulos en el primer cuadro, 1 cuadro, 2 triángulos en el tercero, 2 en el techo
    assert lazos == 2 + 1 + 2 + 2


def test_2_6_grafo_con_esquinas():
    # Grafo completo con las cuatro puntas laterales (tl, tr, bl, br) como vértices
    completo = [
        ('T', 'UL'), ('UL', 'L'), ('L', 'bl'), ('bl', 'LL'), ('LL', 'LR'), ('LR', 'br'), ('br', 'R'), ('R', 'UR'),
        ('UR', 'T'), ('tl', 'UL'), ('UL', 'UR'), ('UR', 'tr'), ('tl', 'L'), ('L', 'LL'), ('LL', 'B'), ('tr', 'R'),
        ('R', 'LR'), ('LR', 'B'), ('T', 'B'),
    ]  # fmt: skip
    n, b, lazos = lazos_por_incidencia(completo)
    assert (n, b) == (12, 19)
    r = s.problema_2_6()
    assert r['nodos'] == n - 4 and r['ramas'] == b - 4  # cada esquina une dos segmentos en una rama
    assert r['lazos independientes'] == lazos == 8


def test_2_7_mallas_visibles():
    r = s.problema_2_7()
    assert r['ramas'] - r['nodos'] + 1 == 3  # tres ventanas en el dibujo


# --- Sección 2.4: LCK y LTK en nodos y lazos que la solución no usó ---


def lck(ramas, nodos):
    """Suma de corrientes que entran a cada nodo: ramas (desde, hacia, i)."""
    return {n: sum(i for a, b, i in ramas if b == n) - sum(i for a, b, i in ramas if a == n) for n in nodos}


def test_2_8_a_2_10_y_2_13_lck_en_todos_los_nodos():
    r = s.problema_2_8()
    i1, i2, i3 = r['i1 [mA]'], r['i2 [mA]'], r['i3 [mA]']
    ramas = [('P', 'A', 8), ('A', 'Q', 12), ('Q', 'P', 9), ('A', 'N', i1), ('P', 'N', i2), ('N', 'Q', i3)]
    assert all(v == pytest.approx(0) for v in lck(ramas, 'ANPQ').values())
    r = s.problema_2_9()
    i1, i2, i3 = r['i1 [A]'], r['i2 [A]'], r['i3 [A]']
    ramas = [
        ('TR', 'TL', 8), ('A', 'TL', 2), ('TL', 'BL', 10), ('BL', 'A', i1), ('A', 'B', 12), ('B', 'TR', i2),
        ('B', 'C', 14), ('C', 'BL', 4), ('C', 'TR', i3),
    ]  # fmt: skip
    assert all(v == pytest.approx(0) for v in lck(ramas, ['TL', 'TR', 'A', 'B', 'BL', 'C']).values())
    r = s.problema_2_10()
    ramas = [('L', 'T', 4), ('T', 'L', r['i1 [A]']), ('T', 'R', r['i2 [A]']), ('R', 'T', -2), ('L', 'R', 3)]
    assert all(v == pytest.approx(0) for v in lck(ramas, 'TLR').values())
    r = s.problema_2_13()
    ramas = [
        ('0', 'TL', r['I1 [A]']), ('n2', 'TL', r['I2 [A]']), ('TL', 'TR', 2), ('n2', 'n3', 7),
        ('TR', 'n3', r['I4 [A]']), ('n2', '0', 3), ('n3', '0', r['I3 [A]']), ('TR', '0', 4),
    ]  # fmt: skip
    assert all(v == pytest.approx(0) for v in lck(ramas, ['0', 'TL', 'n2', 'n3', 'TR']).values())


def test_2_11_2_12_2_14_ltk_en_otros_lazos():
    r = s.problema_2_11()
    assert r['V1 [V]'] == pytest.approx(1 + 2 + r['V2 [V]'])  # lazo exterior
    r = s.problema_2_12()
    assert 10 + r['v2 [V]'] == pytest.approx(15)  # lazo superior b–c–d
    assert -20 - 25 + 10 + r['v1 [V]'] == pytest.approx(0)  # malla izquierda
    assert r['v1 [V]'] == pytest.approx(r['v2 [V]'] + r['v3 [V]'])  # malla derecha
    r = s.problema_2_14()
    v1, v2, v3, v4 = r['V1 [V]'], r['V2 [V]'], r['V3 [V]'], r['V4 [V]']
    assert 3 + v3 - v1 == pytest.approx(0)  # malla superior izquierda: T → ML → MC → T
    assert v1 + 2 + v2 == pytest.approx(0)  # malla superior derecha: T → MC → MR → T
    assert -4 - v3 - v4 == pytest.approx(0)  # malla inferior izquierda: 0 → ML → MC → 0
    assert v4 - 2 - 5 == pytest.approx(0)  # malla inferior derecha


def test_2_15_a_2_25_spice(spice, tmp_path):
    r24 = (3.0, 1.0, 2.0, 3.0, 6.0)  # α, R1, R2, R3, R4 para probar la expresión de 2.24
    v = correr(
        spice,
        tmp_path,
        'seccion_2_4',
        [
            'V15a a15 0 12', 'R15 a15 n15 12', 'V15b n15 0 2', 'V15c n15 m15 8', 'H15 m15 0 V15b 3',
            'V16a a16 0 9', 'R16a a16 o16 6', 'R16b o16 b16 2', 'V16b b16 0 3',
            'V17a tl17 0 24', 'R17a tl17 tr17 1k', 'R17b 0 tr17 1k', 'R17c tr17 br17 1k', 'V17b tr17 br17 10',
            'V17c br17 0 12',
            'V18a p18 0 30', 'R18a p18 q18 3', 'V18b a18 q18 10', 'R18b a18 r18 5', 'V18c r18 0 8',
            'V19a tl19 0 12', 'V19b tl19 tr19 10', 'R19 tr19 br19 3', 'V19c 0 br19 -8',
            'V20 a20 0 36', 'R20 a20 b20 4', 'H20 b20 0 V20 -5',
            'V21 a21 0 15', 'R21a a21 b21 1', 'E21 b21 c21 c21 d21 2', 'R21b c21 d21 5', 'R21c d21 0 2',
            'R22a tl22 0 6', 'R22b tl22 m22 4', 'I22 0 m22 10', 'G22 0 m22 tl22 m22 2',
            'I23 0 a23 6', 'R23a a23 0 2', 'R23b a23 b23 1', 'R23c b23 d23 4', 'R23d d23 0 3', 'R23e d23 0 6',
            'R23f b23 c23 1.2', 'R23g c23 0 8', 'R23h c23 0 12',
            'V24 a24 0 1', f'R24a a24 b24 {r24[1]}', f'R24b b24 0 {r24[2]}', f'F24 c24 0 V24 {-r24[0]}',
            f'R24c c24 0 {r24[3]}', f'R24d c24 0 {r24[4]}',
            'I25 0 a25 5m', 'R25a a25 0 10k', 'G25 0 c25 a25 0 0.01', 'R25b c25 0 5k', 'R25c c25 0 20k',
        ],
    )  # fmt: skip
    r = s.problema_2_15()
    assert v['a15'] - v['n15'] == pytest.approx(r['v [V]'])
    assert v['v15b#branch'] == pytest.approx(r['ix [A]'])
    assert v['o16'] == pytest.approx(s.problema_2_16()['Vo [V]'])
    r = s.problema_2_17()
    assert v['tl17'] - v['tr17'] == pytest.approx(r['v1 [V]'])
    assert -v['tr17'] == pytest.approx(r['v2 [V]'])
    assert v['tr17'] - v['br17'] == pytest.approx(r['v3 [V]'])
    r = s.problema_2_18()
    assert v['v18c#branch'] == pytest.approx(r['I [A]'])
    assert v['a18'] == pytest.approx(r['Vab [V]'])
    r = s.problema_2_19()
    i = (v['tr19'] - v['br19']) / 3
    assert i == pytest.approx(r['I [A]'])
    suministradas = [r['p sum. 12 V [W]'], r['p sum. 10 V [W]'], r['p sum. −8 V [W]']]
    assert sum(suministradas) == pytest.approx(r['p 3 Ω [W]'])  # balance de potencia
    assert r['p sum. 12 V [W]'] == pytest.approx(-12 * v['v19a#branch'])
    assert -v['v20#branch'] == pytest.approx(s.problema_2_20()['io [A]'])
    assert v['c21'] - v['d21'] == pytest.approx(s.problema_2_21()['Vx [V]'])
    r = s.problema_2_22()
    vo = v['tl22'] - v['m22']
    assert vo == pytest.approx(r['Vo [V]'])
    assert -v['m22'] * 2 * vo == pytest.approx(r['p absorbida 2Vo [W]'])
    r = s.problema_2_23()
    assert v['a23'] - v['b23'] == pytest.approx(r['vx [V]'])
    assert v['c23'] ** 2 / 12 == pytest.approx(r['p 12 Ω [W]'])
    assert v['c24'] == pytest.approx(s.ganancia_2_24(*r24))
    assert s.ganancia_2_24(40.0, 1.0, 1.0, 1.0, 1.0) == pytest.approx(-10.0)
    r = s.problema_2_25()
    assert v['c25'] == pytest.approx(r['v 20 kΩ [V]'])
    assert v['c25'] / 20e3 == pytest.approx(r['i 20 kΩ [A]'])


# --- Secciones 2.5 y 2.6: ngspice con fuentes de 1 A para las resistencias equivalentes ---


def test_2_26_a_2_47_spice(spice, tmp_path):
    lineas = [
        'V26 t26 0 32', 'R26a t26 0 2', 'R26b t26 0 4', 'R26c t26 0 8', 'R26d t26 0 16',
        'V27 a27 0 16', 'R27a a27 b27 4', 'R27b b27 0 6',
        'V28 a28 0 40', 'R28a a28 b28 14', 'R28b b28 0 15', 'R28c b28 0 10',
        'I29 0 t29 1', 'R29a t29 m29 1', 'R29b m29 0 1', 'R29c m29 n29 1', 'R29d n29 0 1', 'R29e n29 p29 1',
        'R29f p29 0 1',
        'I30 0 t30 1', 'R30a t30 n30 6', 'R30b n30 0 2', 'R30c n30 m30 6', 'R30d m30 0 2',
        'V31 s31 0 40', 'R31a s31 a31 3', 'R31b a31 0 4', 'R31c a31 0 1', 'R31d a31 0 2',
        'I32 0 m32 20', 'R32a m32 l32 10', 'R32b m32 l32 40', 'Vl32 l32 0 0', 'R32c m32 r32 20', 'R32d m32 r32 30',
        'Vr32 r32 0 0',
        'I33 0 a33 9', 'R33a a33 0 1', 'R33b a33 b33 0.25', 'R33c b33 0 0.5', f'R33d b33 c33 {1 / 6!r}',
        f'R33e c33 0 {1 / 3!r}',
        'V34 a34 0 12', 'R34a a34 b34 20', 'R34b b34 0 40', 'R34c b34 c34 8', 'R34d 0 d34 12', 'R34e c34 d34 40',
        'R34f c34 e34 10', 'R34g e34 f34 20', 'R34h f34 d34 10',
        'V35 t35 0 50', 'R35a t35 m35 70', 'R35b m35 0 20', 'R35c t35 n35 30', 'R35d n35 0 5', 'Vw35 m35 n35 0',
        'V36 s36 0 15', 'R36a s36 a36 10', 'R36b a36 d36 25', 'R36c d36 0 60', 'R36d d36 0 20', 'R36e a36 b36 24',
        'R36f b36 0 20', 'R36g b36 e36 50', 'R36h e36 0 30',
        'V37a tl37 0 20', f'R37 tl37 tm37 {s.problema_2_37()["R [Ω]"]!r}', 'R37b tm37 tr37 10', 'V37b 0 tr37 30',
        'V38 s38 0 40', 'R38a s38 a38 5', 'R38b a38 0 15', 'R38c a38 0 60', 'R38d a38 c38 6', 'R38e a38 c38 12',
        'R38f c38 0 20', 'R38g c38 0 80',
        'I39a 0 t39 1', 'R39a t39 m39 2k', 'R39b m39 t39 1k', 'R39c m39 0 2k', 'R39d t39 0 1k',
        'I39b 0 u39 1', 'R39e u39 n39 4k', 'Vw39 n39 0 0', 'R39f u39 c39 6k', 'R39g n39 c39 12k', 'R39h c39 0 12k',
        'V40 s40 0 10', 'R40a s40 a40 3', 'R40b a40 0 4', 'R40c a40 b40 2', 'R40d b40 0 6', 'R40e b40 c40 1',
        'R40f c40 0 2',
        'I41 0 t41 1', 'R41a t41 a41 30', 'R41b a41 0 60', 'R41c a41 x41 10',
        f'R41d x41 y41 {s.problema_2_41()["R [Ω]"]!r}', 'R41e y41 0 12', 'R41f y41 0 12', 'R41g y41 0 12',
        'I42a 0 a42 1', 'R42a a42 0 5', 'R42b a42 p42 8', 'R42c p42 0 20', 'R42d p42 0 30',
        'I42b 0 t42 1', 'R42e t42 q42 2', 'R42f q42 w42 4', 'R42g q42 w42 8', 'R42h q42 r42 5', 'R42i r42 w42 3',
        'R42j w42 0 5', 'R42k w42 0 10', 'R42l w42 0 4',
        'I43a 0 a43 1', 'R43a a43 n43 5', 'R43b a43 n43 20', 'R43c n43 0 10', 'R43d n43 0 40',
        'I43b 0 c43 1', 'R43e c43 0 80', 'R43f c43 m43 10', 'R43g m43 0 60', 'R43h m43 0 20', 'R43i m43 0 30',
        'I44 0 a44 1', 'Vw44 a44 c44 0', 'R44a a44 m44 20', 'R44b m44 c44 20', 'R44c m44 0 10', 'R44d c44 0 5',
        'I45a 0 a45 1', 'R45a a45 n45 10', 'R45b a45 n45 40', 'R45c a45 n45 20', 'R45d a45 n45 30', 'R45e n45 p45 5',
        'R45f p45 0 50',
        'I45b 0 t45 1', 'R45g t45 x45 5', 'R45h y45 0 15', 'R45i x45 y45 25', 'R45j x45 m45 20', 'R45k x45 c45 30',
        'R45l c45 m45 12', 'R45m m45 d45 60', 'Vw45 c45 d45 0', 'R45n y45 d45 10',
        'V46 s46 0 48', 'R46a s46 a46 4', 'R46b a46 b46 20', 'R46c a46 b46 5', 'R46d b46 c46 15', 'R46e b46 c46 15',
        'R46f b46 c46 15', 'R46g c46 d46 5', 'R46h d46 0 24', 'R46i d46 0 8',
        'I47 0 a47 1', 'R47a a47 d47 10', 'R47b c47 d47 5', 'R47c c47 e47 6', 'R47d d47 f47 20', 'R47e e47 f47 3',
        'Vw47 c47 f47 0', 'R47f e47 0 8',
    ]  # fmt: skip
    v = correr(spice, tmp_path, 'secciones_2_5_y_2_6', lineas)
    r = s.problema_2_26()
    assert -v['v26#branch'] == pytest.approx(r['ix [A]'])
    assert 32 * -v['v26#branch'] == pytest.approx(r['p total [W]'])
    assert v['a27'] - v['b27'] == pytest.approx(s.problema_2_27()['Vo [V]'])
    r = s.problema_2_28()
    assert v['a28'] - v['b28'] == pytest.approx(r['v1 [V]'])
    assert v['b28'] == pytest.approx(r['v2 [V]']) and v['b28'] == pytest.approx(r['v3 [V]'])
    assert v['t29'] == pytest.approx(s.problema_2_29()['Req [Ω]'])
    assert v['t30'] == pytest.approx(s.problema_2_30()['Req [Ω]'])
    r = s.problema_2_31()
    assert -v['v31#branch'] == pytest.approx(r['i1 [A]'])
    assert v['a31'] / 4 == pytest.approx(r['i2 [A]'])
    assert v['a31'] / 1 + v['a31'] / 2 == pytest.approx(r['i3 [A]'])
    r = s.problema_2_32()
    assert v['m32'] / 30 == pytest.approx(r['i1 [A]']) and v['m32'] / 10 == pytest.approx(r['i4 [A]'])
    assert v['vl32#branch'] + v['vr32#branch'] == pytest.approx(20.0)
    r = s.problema_2_33()
    assert v['a33'] == pytest.approx(r['v [V]'])
    assert (v['a33'] - v['b33']) * 4 == pytest.approx(r['i [A]'])
    assert 12 / -v['v34#branch'] == pytest.approx(s.problema_2_34()['Req [Ω]'])
    r = s.problema_2_35()
    assert v['n35'] == pytest.approx(r['Vo [V]']) and v['vw35#branch'] == pytest.approx(r['Io [A]'])
    r = s.problema_2_36()
    assert -v['v36#branch'] == pytest.approx(r['i [A]']) and v['e36'] == pytest.approx(r['Vo [V]'])
    assert v['tl37'] - v['tm37'] == pytest.approx(10.0)
    r = s.problema_2_38()
    assert 40 / -v['v38#branch'] == pytest.approx(r['Req [Ω]'])
    r = s.problema_2_39()
    assert v['t39'] == pytest.approx(r['a) Req [kΩ]'] * 1e3)
    assert v['u39'] == pytest.approx(r['b) Req [kΩ]'] * 1e3)
    assert -v['v40#branch'] == pytest.approx(s.problema_2_40()['I [A]'])
    assert v['t41'] == pytest.approx(50.0)
    r = s.problema_2_42()
    assert v['a42'] == pytest.approx(r['a) Rab [Ω]']) and v['t42'] == pytest.approx(r['b) Rab [Ω]'])
    r = s.problema_2_43()
    assert v['a43'] == pytest.approx(r['a) Rab [Ω]']) and v['c43'] == pytest.approx(r['b) Rab [Ω]'])
    assert v['a44'] == pytest.approx(s.problema_2_44()['Rab [Ω]'])
    r = s.problema_2_45()
    assert v['a45'] == pytest.approx(r['a) Rab [Ω]']) and v['t45'] == pytest.approx(r['b) Rab [Ω]'])
    assert -v['v46#branch'] == pytest.approx(s.problema_2_46()['I [A]'])
    assert v['a47'] == pytest.approx(s.problema_2_47()['Rab [Ω]'])


def test_2_31_balance_de_potencia_y_2_32_lck():
    r = s.problema_2_31()
    disipada = 3 * r['i1 [A]'] ** 2 + 4 * r['i2 [A]'] ** 2 + r['i4 [A]'] ** 2 + 2 * r['i5 [A]'] ** 2
    assert disipada == pytest.approx(40 * r['i1 [A]'])
    r = s.problema_2_32()
    v = 10 * r['i4 [A]']
    assert sum(r[k] for k in ('i1 [A]', 'i2 [A]', 'i3 [A]', 'i4 [A]')) == pytest.approx(20.0)  # LCK
    assert [v / 30, v / 20, v / 40] == pytest.approx([r['i1 [A]'], r['i2 [A]'], r['i3 [A]']])


# --- Sección 2.7 ---


def test_2_48_2_49_resistencia_entre_pares_de_terminales():
    """Estrella y delta equivalentes ven la misma resistencia entre cada par de terminales con el tercero abierto."""

    def pares_estrella(r1, r2, r3):  # terminales a, b, c
        return [r1 + r2, r2 + r3, r3 + r1]

    def pares_delta(ra, rb, rc):  # Ra = b–c, Rb = c–a, Rc = a–b
        return [par(rc, ra + rb), par(ra, rb + rc), par(rb, rc + ra)]

    r = s.problema_2_48()
    for inciso, estrella in (('a', (10, 10, 10)), ('b', (30, 20, 50))):
        delta = [r[f'{inciso}) {k}'] for k in ('Ra (b–c) [Ω]', 'Rb (c–a) [Ω]', 'Rc (a–b) [Ω]')]
        assert pares_delta(*delta) == pytest.approx(pares_estrella(*estrella))
    r = s.problema_2_49()
    for inciso, delta in (('a', (12, 12, 12)), ('b', (10, 30, 60))):
        estrella = [r[f'{inciso}) {k}'] for k in ('R1 (a) [Ω]', 'R2 (b) [Ω]', 'R3 (c) [Ω]')]
        assert pares_estrella(*estrella) == pytest.approx(pares_delta(*delta))


def test_2_50_a_2_57_spice(spice, tmp_path):
    r50 = s.problema_2_50()['R [Ω]']
    lineas = [
        'I50 0 t50 30m', f'R50a t50 m50 {r50!r}', f'R50b t50 n50 {r50!r}', f'R50c m50 n50 {r50!r}',
        f'R50d m50 0 {r50!r}', f'R50e n50 0 {r50!r}',
        'I51a 0 a51 1', 'R51a a51 0 30', 'R51b a51 m51 10', 'R51c a51 n51 20', 'R51d m51 n51 10', 'R51e m51 0 10',
        'R51f n51 0 20',
        'I51b 0 t51 1', 'R51g t51 x51 25', 'R51h x51 y51 10', 'R51i x51 z51 30', 'R51j y51 z51 20', 'R51k y51 0 5',
        'R51l z51 0 15',
        *ramas_a_netlist(s.RAMAS_2_52, '52', tierra='t2'),
        'I52 0 t152 1',
        'I53a 0 a53 1', 'R53a a53 x53 20', 'R53b x53 p53 30', 'R53c x53 q53 60', 'R53d p53 q53 10', 'R53e p53 c53 40',
        'R53f q53 c53 50', 'R53g c53 0 80',
        *ramas_a_netlist(s.RAMAS_2_53B, '53b', tierra='b'),
        'I53b 0 a53b 1',
        'I54a 0 a54 1', 'R54a a54 n54 50', 'R54b n54 0 100', 'R54c n54 m54 150', 'R54d m54 c54 60',
        'R54e m54 d54 100', 'R54f 0 d54 150',
        'I54b 0 cc54 1', 'R54g aa54 nn54 50', 'R54h nn54 bb54 100', 'R54i nn54 mm54 150', 'R54j mm54 cc54 60',
        'R54k mm54 0 100', 'R54l bb54 0 150',
        'V55 t55 0 24', 'R55a t55 l55 20', 'R55b t55 r55 60', 'R55c l55 r55 40', 'R55d l55 0 10', 'R55e r55 w55 50',
        'R55f 0 w55 20',
        'V56 s56 0 100', 'R56a s56 a56 16', 'R56b a56 0 35', 'R56c a56 b56 15', 'R56d a56 c56 30', 'R56e b56 0 12',
        'R56f b56 c56 10', 'R56g c56 0 20',
        'V57 s57 0 20', 'R57 s57 a57 4', *ramas_a_netlist(s.RAMAS_2_57, '57'),
    ]  # fmt: skip
    v = correr(spice, tmp_path, 'seccion_2_7', lineas)
    assert v['t50'] * 30e-3 == pytest.approx(0.8)
    assert v['m50'] == pytest.approx(v['n50'])  # puente equilibrado
    r = s.problema_2_51()
    assert v['a51'] == pytest.approx(r['a) Rab [Ω]']) and v['t51'] == pytest.approx(r['b) Rab [Ω]'])
    assert v['t152'] == pytest.approx(s.problema_2_52()['Req [Ω]'])
    r = s.problema_2_53()
    assert v['a53'] == pytest.approx(r['a) Rab [Ω]']) and v['a53b'] == pytest.approx(r['b) Rab [Ω]'])
    r = s.problema_2_54()
    assert v['a54'] == pytest.approx(r['a) Rab [Ω]']) and v['cc54'] == pytest.approx(r['b) Rcd [Ω]'])
    assert -v['v55#branch'] == pytest.approx(s.problema_2_55()['Io [A]'])
    assert v['a56'] == pytest.approx(s.problema_2_56()['V [V]'])
    r = s.problema_2_57()
    assert -v['v57#branch'] == pytest.approx(r['I [A]'])
    assert 20 / -v['v57#branch'] == pytest.approx(r['Req [Ω]'])


def test_2_53b_con_el_triangulo_interior_en_estrella():
    # El triángulo interior L–R–M (30 Ω cada lado) pasa a una estrella de 10 Ω con centro O.
    rl, rr, rm = s.delta_a_estrella(30.0, 30.0, 30.0)
    # Quedan: a–L 30, a–R 30, L–b 30, R–BR 30, b–M 30, M–BR 30 y la estrella O–L, O–R, O–M de 10 Ω.
    ramas = [
        ('a', 'L', 30.0), ('a', 'R', 30.0), ('L', 'b', 30.0), ('R', 'BR', 30.0), ('b', 'M', 30.0), ('M', 'BR', 30.0),
        ('O', 'L', rl), ('O', 'R', rr), ('O', 'M', rm),
    ]  # fmt: skip
    assert s._req(ramas, 'a', 'b') == pytest.approx(s.problema_2_53()['b) Rab [Ω]'])


# --- Sección 2.8 ---


def test_2_58_a_2_75_spice(spice, tmp_path):
    r74 = s.problema_2_74()
    lineas = [
        'V58 s58 0 210', 'R58a s58 a58 40', 'R58b a58 0 160', 'R58c a58 0 80',
        'I67a 0 a67 2m', 'R67a a67 0 5k', 'R67b a67 b67 1k', 'R67c b67 0 4k',
        'I67b 0 c67 2m', 'R67d c67 0 5k', 'R67e c67 d67 1k', 'R67f d67 0 4k', 'R67g d67 0 6k',
        'I67c 0 e67 2m', 'R67h e67 0 5k', 'R67i e67 f67 1k', 'R67j f67 0 4k', 'R67k f67 0 36k',
        'V68a a68 0 4', 'R68a a68 b68 16', 'R68b b68 0 40', 'R68c b68 0 60',
        'V68b c68 0 4', 'R68d c68 m68 16', 'R68e m68 d68 1', 'R68f d68 0 40', 'R68g d68 0 60',
        'V70 t70 0 25', 'R70a t70 a70 8k', 'R70b a70 0 12k', 'R70c t70 b70 15k', 'R70d b70 0 10k',
        'V72 s72 0 10', 'R72 s72 vo72 1', *ramas_a_netlist(s.RAMAS_2_72, '72'),
        'I73 0 t73 1', 'R73a t73 m73 20', 'R73b m73 0 45', 'R73c t73 0 65',
        'V74a a74 0 6', f'R74a a74 b74 {0.03 + r74["R3 [Ω]"]!r}',
        'V74b c74 0 6', f'R74b c74 d74 {0.03 + r74["R3 [Ω]"] + r74["R2 [Ω]"]!r}',
        'V74c e74 0 6', f'R74c e74 f74 {0.03 + r74["R3 [Ω]"] + r74["R2 [Ω]"] + r74["R1 [Ω]"]!r}',
        'Vb74 b74 0 0', 'Vd74 d74 0 0', 'Vf74 f74 0 0',
        'I75 0 a75 1', *ramas_a_netlist(s.ramas_divisor(1), '75', tierra='b'),
    ]  # fmt: skip
    v = correr(spice, tmp_path, 'seccion_2_8', lineas)
    assert v['a58'] == pytest.approx(120.0)  # la lámpara queda a su tensión nominal
    r = s.problema_2_67()
    assert v['b67'] == pytest.approx(r['a) Vo [V]']) and v['d67'] == pytest.approx(r["b) Vo' [V]"])
    assert abs(v['b67'] - v['f67']) / v['b67'] * 100 == pytest.approx(r['d) error 36 kΩ [%]'])
    r = s.problema_2_68()
    assert -v['v68a#branch'] == pytest.approx(r['a) I [A]']) and -v['v68b#branch'] == pytest.approx(r["b) I' [A]"])
    r = s.problema_2_70()
    assert v['a70'] == pytest.approx(r['a) va [V]']) and v['b70'] == pytest.approx(r['a) vb [V]'])
    assert v['b70'] - v['a70'] == pytest.approx(r['b) vb [V]']) and -v['a70'] == pytest.approx(r['b) vo [V]'])
    assert v['vo72'] == pytest.approx(s.problema_2_72()['Vo [V]'])
    assert v['p72'] == pytest.approx(v['q72'])  # el 2 Ω central no conduce
    assert (v['t73'] - v['m73']) / 20 == pytest.approx(0.5)  # la lectura cae a la mitad de 1 A
    assert [v['vb74#branch'], v['vd74#branch'], v['vf74#branch']] == pytest.approx([5.0, 3.0, 1.0])
    assert v['a75'] == pytest.approx(s.problema_2_75()['Rab [Ω]'])


def test_2_59_a_2_66_por_otra_via():
    i = s.problema_2_59()['I [A]']
    r = s.problema_2_60()
    resistencias = [100 / r[k] for k in ('I 30 W [A]', 'I 40 W [A]', 'I 50 W [A]')]
    assert 100 / sum(resistencias) == pytest.approx(i)  # las mismas lámparas en serie dan la corriente del 2.59
    r = s.problema_2_61()
    assert r['lámparas'] == 'R1 y R3'
    assert 70 / r['I [A]'] ** 2 == pytest.approx(par(80, 100))
    assert 1.14 <= r['I [A]'] <= 1.26
    for (x, y), (_, corriente, costo) in s.opciones_2_61().items():
        if costo < r['costo [USD]']:
            assert not 1.14 <= corriente <= 1.26, (x, y)
    r = s.problema_2_62()
    costo_a = 110 * 8 / 1e3 * 10 * 365 * 0.06
    costo_b = 110 * 2 / 1e3 * 10 * 365 * 0.06
    assert r['costo anual [USD]'] == pytest.approx(costo_a + costo_b)
    r = s.problema_2_63()
    i_medidor = 5.0 * r['R derivación [Ω]'] / (r['R derivación [Ω]'] + 100)  # divisor de corriente
    assert i_medidor == pytest.approx(2e-3)
    r = s.problema_2_64()
    assert [110 / r['R [Ω]'], 110 / (r['R [Ω]'] + r['Rx [Ω]'])] == pytest.approx([10.0, 1.0])
    assert 50 / (s.problema_2_65()['Rn [Ω]'] + 1e3) == pytest.approx(10e-3)
    r = s.problema_2_66()
    rn = r['a) Rn [kΩ]'] * 1e3
    assert 50 / (rn + 200e3) == pytest.approx(50e-6)
    assert (50 * rn / (rn + 200e3)) ** 2 / rn * 1e3 == pytest.approx(r['b) p [mW]'])  # p = v²/R


def test_2_69_y_2_71_por_otra_via():
    r = s.problema_2_69()
    for inciso, r2 in (('a', 1e3), ('b', 10e3), ('c', 100e3)):
        vo = r[f'{inciso}) Vo sin medidor [V]']
        assert (40 - vo) / 30e3 == pytest.approx(vo / r2)  # LCK en el nodo de salida
        vm = r[f'{inciso}) Vo con medidor [V]']
        assert (40 - vm) / 30e3 == pytest.approx(vm / r2 + vm / 100e3)
    rl = s.problema_2_71()['RL [Ω]']
    assert 30 * rl / (20 + rl) == pytest.approx(rl * 1.0)


# --- Mayor extensión ---


def test_2_76_2_78_2_82_2_83_spice(spice, tmp_path):
    alfa, r = 0.3, 1e3
    r83 = s.problema_2_83()
    lineas = [
        'I76 0 a76 1', *ramas_a_netlist(s.ramas_divisor(2), '76', tierra='b'),
        'V78 s78 0 1', f'R78a s78 o78 {r!r}', f'R78b o78 w78 {(1 - alfa) * r!r}', f'R78c w78 0 {alfa * r!r}',
        'Vw78 w78 0 0',
        *[f'R82{k}{j} {a}{k} {b}{k} {x!r}' for k in 'abc' for j, (a, b, x) in enumerate(s.RAMAS_2_82)],
        'I82a 0 t1a 1', 'Vw82a t2a 0 0', 'I82b 0 t1b 1', 'Vw82b t3b 0 0', 'I82c 0 t1c 1', 'Vw82c t4c 0 0',
        'V83 b83 0 24', 'R83f b83 f83 2', 'R83d2 f83 0 1200', f'R83a f83 m83 {r83["R1 [Ω]"]!r}',
        f'R83b m83 0 {r83["R2 [Ω]"]!r}', 'R83d1 m83 0 1800',
    ]  # fmt: skip
    v = correr(spice, tmp_path, 'mayor_extension', lineas)
    assert v['a76'] == pytest.approx(s.problema_2_76()['Rab [Ω]'])
    assert v['o78'] == pytest.approx(s.ganancia_2_78(alfa))
    r = s.problema_2_82()
    assert v['t1a'] == pytest.approx(r['a) R12 [Ω]'])
    assert v['t1b'] == pytest.approx(r['b) R13 [Ω]'])
    assert v['t1c'] == pytest.approx(r['c) R14 [Ω]'])
    assert -v['v83#branch'] * 1e3 == pytest.approx(r83['I fusible [mA]'])
    assert -v['v83#branch'] < 60e-3
    assert v['m83'] == pytest.approx(r83['V dispositivo 1 [V]'])
    assert v['f83'] == pytest.approx(r83['V dispositivo 2 [V]'])


def test_2_78_extremos_del_cursor():
    assert s.ganancia_2_78(0.0) == pytest.approx(0.5)  # sin cortocircuito: divisor R–R
    assert s.ganancia_2_78(1.0) == pytest.approx(0.0)  # todo el potenciómetro en cortocircuito


def test_2_77_combinaciones_y_minimo():
    assert par(20, 20, 20, 20) == pytest.approx(5.0)
    assert 300 + 1.8 + par(20, 20) == pytest.approx(311.8)
    assert 24e3 + par(24e3, 24e3 + 24e3) == pytest.approx(40e3)
    assert par(56e3, 56e3) + 24e3 + 300 + 20 == pytest.approx(52.32e3)
    niveles = s.combinaciones_minimas()
    r = s.problema_2_77()
    for clave, meta in (('a) 5 Ω', 5.0), ('b) 311.8 Ω', 311.8), ('c) 40 kΩ', 40e3), ('d) 52.32 kΩ', 52.32e3)):
        minimo = min(k for k, valores in niveles.items() for x in valores if math.isclose(x, meta, rel_tol=1e-9))
        assert f'({minimo} resistores)' in r[clave]


def test_2_79_a_2_81_por_otra_via():
    rx = s.problema_2_79()['Rx [Ω]']
    r_carga = 6**2 / 0.240
    assert 9 * r_carga / (r_carga + rx) == pytest.approx(6.0)  # divisor con el sacapuntas como resistor
    p = s.problema_2_80()['p 4 Ω [W]']
    assert p * 4 == pytest.approx(12 * 10)  # misma tensión: p·R constante
    r = s.problema_2_81()
    r1, r2 = r['R1 [kΩ]'], r['R2 [kΩ]']
    rp = par(r2, 5.0)
    assert r1 + rp == pytest.approx(40.0)
    assert rp / (r1 + rp) == pytest.approx(0.05)


def test_2_83_corrientes_de_diseno():
    r = s.problema_2_83()
    i_r1 = (24 - 9) / r['R1 [Ω]']
    i_r2 = 9 / r['R2 [Ω]']
    assert i_r1 == pytest.approx(i_r2 + 0.045 / 9)  # LCK en el nodo del dispositivo 1
    assert 0.480 / 24 + i_r1 < 60e-3


def test_no_hay_combinaciones_con_menos_resistores_para_2_77():
    niveles = s.combinaciones_minimas(maximo=4)
    todos = {x for k in range(1, 5) for x in niveles[k]}
    assert not any(math.isclose(x, 52.32e3, rel_tol=1e-9) for x in todos)
    tres = {x for k in range(1, 4) for x in niveles[k]}
    for meta in (5.0, 311.8, 40e3):
        assert not any(math.isclose(x, meta, rel_tol=1e-9) for x in tres)


def test_divisor_es_simetrico():
    for niveles in (1, 2):
        v = s._nodal(s.ramas_divisor(niveles), {'a': 1.0}, referencia='b')
        for a, b in itertools.combinations(sorted(v), 2):
            if a.endswith('p') and b == a[:-1] + 'q':
                assert v[a] == pytest.approx(v[b])
