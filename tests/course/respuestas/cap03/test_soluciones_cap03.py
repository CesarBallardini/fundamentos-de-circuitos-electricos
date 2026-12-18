"""Pruebas de las soluciones del capítulo 3: completitud y una comprobación independiente por problema.

Las soluciones usan análisis nodal o de lazo; las pruebas vuelven a transcribir cada figura como netlist de ngspice
(con amperímetros de 0 V y fuentes controladas por corriente donde la figura controla con una corriente, en lugar de
las expresiones en tensiones de nodo del módulo) y comparan. Las netlists se agrupan por sección para correr pocas
simulaciones: cada problema lleva su número en los nombres de nodos y elementos (prefijar). Se agregan otras
comprobaciones: los problemas repetidos por lazos dan lo mismo que por nodos, los redibujos planos cumplen la
fórmula de Euler y las ecuaciones por inspección se satisfacen con las tensiones de ngspice.
"""

import inspect
import pathlib
import re

import numpy as np
import pytest
import soluciones_cap03 as s

RAIZ = pathlib.Path(__file__).resolve().parents[4]
AQUI = RAIZ / 'src' / 'course' / 'respuestas' / 'cap03'


def prefijar(num, lineas):
    """Líneas de netlist de un problema con su número en los nombres: nodo x → p{num}x, elemento Ra → R{num}xa.

    Cada línea es «Nombre nodos… resto»: R, V e I tienen 2 nodos; E y G, 4; F y H, 2 más la fuente de control.
    """
    salida = []
    for linea in lineas:
        nombre, *resto = linea.split()
        tipo = nombre[0].upper()
        cantidad = 4 if tipo in 'EG' else 2
        elemento = lambda x: f'{x[0]}{num}x{x[1:]}'  # noqa: E731
        nodos = ['0' if n == '0' else f'p{num}{n}' for n in resto[:cantidad]]
        cola = resto[cantidad:]
        if tipo in 'FH':
            cola = [elemento(cola[0]), *cola[1:]]
        salida.append(' '.join([elemento(nombre), *nodos, *cola]))
    return salida


def correr(spice, tmp_path, nombre, circuitos):
    """Corre en ngspice los circuitos {num: líneas} juntos (análisis .op) y devuelve una función de consulta.

    La función devuelve, para (num, 'x'), la tensión del nodo x del problema num y, para (num, 'i', 'Va'), la
    corriente de la fuente Va (de su borne + a su borne − por dentro de la fuente).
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


def aprox(x):
    return pytest.approx(x, rel=1e-6, abs=1e-7)


# --- Completitud ---


def test_hay_una_funcion_por_problema():
    funciones = {
        int(nombre.rsplit('_', 1)[1])
        for nombre, _ in inspect.getmembers(s, inspect.isfunction)
        if re.fullmatch(r'problema_3_\d+', nombre)
    }
    assert funciones == set(s.PROBLEMAS) == set(range(1, 94))


def test_secciones_cubren_todos_los_problemas_una_vez():
    numeros = [n for r in s.SECCIONES.values() for n in r]
    assert sorted(numeros) == list(s.PROBLEMAS)


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_resultado_bien_formado(n):
    resultado = getattr(s, f'problema_3_{n}')()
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


# --- Secciones 3.2 y 3.3: análisis nodal ---

CIRCUITOS_NODAL = {
    1: ['Va a 0 9', 'Ra a n 1k', 'Rb n 0 2k', 'Rc n b 4k', 'Vb b 0 6'],
    2: ['Ra v1 0 10', 'Rb v1 0 5', 'Rc v1 v2 2', 'Ia v1 v2 6', 'Rd v2 0 4', 'Ib 0 v2 3'],
    3: ['Ia 0 vo 10', 'Ra vo 0 10', 'Rb vo 0 20', 'Rc vo 0 30', 'Ib vo 0 2', 'Rd vo 0 60'],
    4: ['Ia 0 a 4', 'Ra a 0 5', 'Rb a 0 10', 'Ib b a 2', 'Rc b 0 10', 'Rd b 0 5', 'Ic 0 b 5'],
    5: ['Va t x 30', 'Ra x 0 2k', 'Vb t y 20', 'Rb y 0 5k', 'Rc t 0 4k'],
    6: ['Va l 0 12', 'Ra l vo 4', 'Rb vo 0 6', 'Vb vo r 10', 'Rc r 0 2'],
    7: ['Ia 0 n 2', 'Ra n 0 10', 'Rb n 0 20', 'Ga n 0 n 0 0.2'],
    8: ['Ra a 0 2', 'Rb a b 3', 'Va b d 3', 'Rc d 0 1', 'Rd b c 5', 'Ea c 0 a 0 4'],
    9: ['Va s 0 24', 'Ra s m 250', 'Vm m a 0', 'Rb a 0 50', 'Ha a b Vm 60', 'Rc b 0 150'],
    10: ['Ra l r 1', 'Ia l m 4', 'Rb l z 8', 'Vz z 0 0', 'Fa m r Vz 2', 'Rc m 0 2', 'Rd r 0 4'],
    11: ['Va s 0 36', 'Ra s vo 1', 'Rb vo 0 2', 'Rc vo t 4', 'Vb 0 t 12'],
    12: ['Va s 0 30', 'Ra s a 10', 'Rb a z 2', 'Vz z 0 0', 'Rc a b 1', 'Fa 0 b Vz 4', 'Rd b 0 5'],
    13: ['Ra v1 0 8', 'Rb v1 x 2', 'Va x v2 2', 'Rc v2 0 4', 'Ia 0 v2 3'],
    14: ['Va d 0 40', 'Ra d a 1', 'Ia a b 5', 'Rb a b 2', 'Rc b 0 4', 'Rd b c 8', 'Vb 0 c 20'],
    15: [f'Ra l 0 {1 / 6!r}', 'Va l m 10', 'Rb m 0 0.2', f'Rc m r {1 / 3!r}', 'Ia l r 2', 'Ib 0 r 4'],
    16: ['Ia 0 v1 2', 'Ra v1 0 1', 'Rb v1 v3 0.5', 'Ea v1 v2 v2 0 2', 'Rc v2 0 0.25', 'Rd v2 v3 0.125',
         'Va v3 0 13'],
    17: ['Vm a y 0', 'Ra y t 4', 'Rb t b 2', 'Rc t 0 8', 'Va a 0 60', 'Rd a b 10', 'Fa 0 b Vm 3'],
    18: ['Va n3 n1 10', 'Ra n1 n2 2', 'Rb n2 n3 2', 'Rc n1 0 4', 'Rd n3 0 8', 'Ia 0 n2 5'],
    19: ['Ia 0 v1 5', 'Ra v1 0 4', 'Rb v1 v2 8', 'Rc v2 0 2', 'Rd v2 v3 4', 'Ib v1 v3 3', 'Re v1 v3 2',
         'Rf v3 d 8', 'Va d 0 12'],
    20: ['Va v1 v3 12', 'Vm v3 z 0', 'Ra z 0 4', 'Ha v1 v2 Vm 2', 'Rb v2 v3 2', 'Rc v1 0 4', 'Rd v2 0 1'],
    21: ['Ia 0 v1 3m', 'Ra v1 v2 4k', 'Rb v1 x 2k', 'Ea v2 x v2 0 3', 'Rc v2 0 1k'],
    22: ['Va s 0 12', 'Ra s v1 2', 'Rb v1 0 4', 'Ia v1 v2 3', 'Rc v1 v2 8', 'Rd v2 y 1', 'Ea 0 y s v1 5'],
    23: ['Va s 0 30', 'Ra s a 1', 'Rb a 0 2', 'Rc a b 4', 'Ea b c a 0 2', 'Rd c 0 16', 'Ia 0 c 3'],
    24: ['Ra a 0 1', 'Rb a b 8', 'Ia m a 4', 'Rc m 0 2', 'Rd m b 4', 'Re b 0 2', 'Ib b c 2', 'Rf c 0 1'],
    25: ['Ia 0 v1 4', 'Ra v1 v2 1', 'Rb v1 v4 20', 'Rc v2 0 8', 'Rd v2 v3 10', 'Re v4 v3 10', 'Rf v3 0 20',
         'Rg v4 0 30'],
    26: ['Ia v1 v3 3', 'Vm v1 z 0', 'Ra z v3 10', 'Rb v1 v2 5', 'Rc v2 v3 5', 'Rd v1 a 20', 'Va a 0 15',
         'Re v2 b 5', 'Ha b 0 Vm 4', 'Rf v3 c 15', 'Vb 0 c 10'],
    27: ['Ia 0 v1 2', 'Ib 0 v3 4', 'Ra v1 0 0.5', 'Rb v3 0 0.5', 'Rc v1 v2 1', 'Rd v2 v3 1', 'Vm v2 z 0',
         'Re z 0 0.25', 'Rf v1 v3 0.25', 'Fa v1 v3 Vm 1'],
    28: ['Ra c d 10', 'Rb c 0 5', 'Rc c b 4', 'Rd d 0 20', 'Re b 0 8', 'Rf a 0 16', 'Rg d p 4', 'Va a p 30',
         'Rh b q 8', 'Vb q a 45'],
    29: ['Ra x1 x4 1', 'Rb x4 x3 1', 'Ia 0 x4 2', f'Rc x4 0 {1 / 3!r}', 'Ib x1 0 5', 'Rd x1 0 0.5',
         'Re x2 0 0.5', 'Rf x1 x2 1', 'Rg x2 x3 0.25', 'Ic 0 x3 6'],
    30: ['Va s 0 100', 'Ra s n1 10', 'Rb n1 d 20', 'Ea d 0 vo 0 4', 'Vm 0 y 0', 'Rc y p 40', 'Vb 0 p 120',
         'Fa 0 vo Vm 2', 'Rd vo 0 80'],
    31: ['Ia 0 v1 1', 'Ra v1 0 4', 'Vm v3 z 0', 'Rb z 0 4', 'Ha v2 v1 Vm 4', 'Rc v2 0 1', 'Ga v3 v2 v1 v3 2',
         'Rd v1 v3 1', 'Re v3 t 2', 'Va t 0 10'],
    32: ['Ia 0 v1 4m', 'Ra v1 v3 5k', 'Va v2 v1 10', 'Vb v2 v3 20', 'Vc v2 0 12', 'Rb v3 0 10k'],
}  # fmt: skip


def test_3_1_a_3_32_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'secciones_3_2_y_3_3', CIRCUITOS_NODAL)
    assert s.problema_3_1()['Ix [mA]'] == aprox(v(1, 'n') / 2e3 * 1e3)
    r = s.problema_3_2()
    assert (r['v1 [V]'], r['v2 [V]']) == (aprox(v(2, 'v1')), aprox(v(2, 'v2')))
    r = s.problema_3_3()
    assert r['vo [V]'] == aprox(v(3, 'vo'))
    assert [r[f'I{k} [A]'] for k in range(1, 5)] == aprox([v(3, 'vo') / x for x in (10, 20, 30, 60)])
    r = s.problema_3_4()
    assert [r['I1 [A]'], r['I2 [A]']] == aprox([v(4, 'a') / 5, v(4, 'a') / 10])
    assert [r['I3 [A]'], r['I4 [A]']] == aprox([v(4, 'b') / 10, v(4, 'b') / 5])
    assert s.problema_3_5()['vo [V]'] == aprox(v(5, 't'))
    r = s.problema_3_6()
    assert r['vo [V]'] == aprox(v(6, 'vo'))
    assert r['I1 [A]'] == aprox(v(6, 'i', 'Va'))
    assert [r['I2 [A]'], r['I3 [A]']] == aprox([v(6, 'vo') / 6, v(6, 'r') / 2])
    assert s.problema_3_7()['Vx [V]'] == aprox(v(7, 'n'))
    assert s.problema_3_8()['vo [V]'] == aprox(v(8, 'a'))
    assert s.problema_3_9()['Ib [mA]'] == aprox(v(9, 'i', 'Vm') * 1e3)
    assert s.problema_3_10()['Io [A]'] == aprox(v(10, 'i', 'Vz'))
    r = s.problema_3_11()
    vo = v(11, 'vo')
    assert r['vo [V]'] == aprox(vo)
    assert [r['p 1 Ω [W]'], r['p 2 Ω [W]'], r['p 4 Ω [W]']] == aprox(
        [(36 - vo) ** 2, vo**2 / 2, (vo - v(11, 't')) ** 2 / 4]
    )
    assert s.problema_3_12()['Vo [V]'] == aprox(v(12, 'b'))
    r = s.problema_3_13()
    assert (r['v1 [V]'], r['v2 [V]']) == (aprox(v(13, 'v1')), aprox(v(13, 'v2')))
    assert s.problema_3_14()['vo [V]'] == aprox(v(14, 'b'))
    r = s.problema_3_15()
    assert r['io [A]'] == aprox(6 * v(15, 'l'))
    assert r['p 3 S [W]'] == aprox(3 * (v(15, 'm') - v(15, 'r')) ** 2)
    assert r['p 5 S [W]'] == aprox(5 * v(15, 'm') ** 2)
    r = s.problema_3_16()
    assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(16, f'v{k}') for k in (1, 2, 3)])
    assert s.problema_3_17()['i1 [A]'] == aprox(v(17, 'i', 'Vm'))
    r = s.problema_3_18()
    assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(18, f'n{k}') for k in (1, 2, 3)])
    for n in (19, 20, 26, 27):
        r = getattr(s, f'problema_3_{n}')()
        assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(n, f'v{k}') for k in (1, 2, 3)]), n
    r = s.problema_3_21()
    assert (r['v1 [V]'], r['v2 [V]']) == (aprox(v(21, 'v1')), aprox(v(21, 'v2')))
    r = s.problema_3_22()
    assert (r['v1 [V]'], r['v2 [V]']) == (aprox(v(22, 'v1')), aprox(v(22, 'v2')))
    assert s.problema_3_23()['vo [V]'] == aprox(v(23, 'a'))
    assert s.problema_3_24()['Vo [V]'] == aprox(v(24, 'a') - v(24, 'b'))
    r = s.problema_3_25()
    assert [r[f'v{k} [V]'] for k in range(1, 5)] == aprox([v(25, f'v{k}') for k in range(1, 5)])
    r = s.problema_3_28()
    assert [r[f'v{k} [V]'] for k in 'abcd'] == aprox([v(28, k) for k in 'abcd'])
    r = s.problema_3_29()
    assert [r[f'V{k} [V]'] for k in range(1, 5)] == aprox([v(29, f'x{k}') for k in range(1, 5)])
    r = s.problema_3_30()
    assert (r['vo [V]'], r['Io [A]']) == (aprox(v(30, 'vo')), aprox(v(30, 'i', 'Vm')))
    r = s.problema_3_31()
    assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(31, f'v{k}') for k in (1, 2, 3)])
    r = s.problema_3_32()
    assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(32, f'v{k}') for k in (1, 2, 3)])


def test_3_11_y_3_15_balance_de_potencia():
    r = s.problema_3_11()
    vo = r['vo [V]']
    entregada = 36 * (36 - vo) / 1 + 12 * (vo + 12) / 4  # la de 12 V entrega su corriente por el borne + (tierra)
    assert sum(r[k] for k in r if k.startswith('p ')) == aprox(entregada)
    r = s.problema_3_15()
    disipada = r['p 6 S [W]'] + r['p 5 S [W]'] + r['p 3 S [W]']
    v = s._nodal([('G', 'L', '0', 6.0), ('V', 'L', 'M', 10.0, 'V10'), ('G', 'M', '0', 5.0), ('G', 'M', 'R', 3.0),
                  ('I', 'L', 'R', 2.0), ('I', '0', 'R', 4.0)])  # fmt: skip
    entregada = -10 * v['i(V10)'] + 2 * (v['R'] - v['L']) + 4 * v['R']
    assert disipada == aprox(entregada)


# --- Secciones 3.4 y 3.5: análisis de lazo ---


def caras_validas(ramas, caras):
    """Cada cara es un ciclo, cada rama está en dos caras y n − b + f = 2 (un dibujo plano, fórmula de Euler)."""
    for cara in caras:
        grado = {}
        for r in cara:
            for nodo in ramas[r]:
                grado[nodo] = grado.get(nodo, 0) + 1
        if any(g != 2 for g in grado.values()):
            return False
    nodos = {n for par in ramas.values() for n in par}
    return all(sum(c.count(r) for c in caras) == 2 for r in ramas) and len(nodos) - len(ramas) + len(caras) == 2


@pytest.mark.parametrize(
    ('ramas', 'caras'),
    [
        (s.RAMAS_3_33A, s.CARAS_3_33A),
        (s.RAMAS_3_33B, s.CARAS_3_33B),
        (s.RAMAS_3_34A, s.CARAS_3_34A),
        (s.RAMAS_3_34B, s.CARAS_3_34B),
    ],
)
def test_3_33_3_34_redibujos_planos(ramas, caras):
    assert caras_validas(ramas, caras)


def test_3_34b_no_es_k5():
    pares = {frozenset(p) for p in s.RAMAS_3_34B.values()}
    assert len(pares) == 9 and frozenset(('M', 'D')) not in pares


def test_repetidos_por_lazos_coinciden_con_nodal():
    assert s.problema_3_35()['vo [V]'] == aprox(s.problema_3_5()['vo [V]'])
    r36, r6 = s.problema_3_36(), s.problema_3_6()
    assert [r36[k] for k in r6 if k != 'metodo'] == aprox([r6[k] for k in r6 if k != 'metodo'])
    assert s.problema_3_37()['vo [V]'] == aprox(s.problema_3_8()['vo [V]'])
    r47, r19 = s.problema_3_47(), s.problema_3_19()
    assert [r47[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([r19[f'v{k} [V]'] for k in (1, 2, 3)])
    assert s.problema_3_50()['io [A]'] == aprox(s.problema_3_17()['i1 [A]'])
    assert s.problema_3_51()['vo [V]'] == aprox(s.problema_3_14()['vo [V]'])
    r59, r30 = s.problema_3_59(), s.problema_3_30()
    assert (r59['vo [V]'], r59['Io [A]']) == (aprox(r30['vo [V]']), aprox(r30['Io [A]']))
    r75, r58 = s.problema_3_75(), s.problema_3_58()
    assert [r75[f'i{k} [A]'] for k in (1, 2, 3)] == aprox([r58[f'i{k} [A]'] for k in (1, 2, 3)])


CIRCUITOS_LAZO = {
    38: ['Ra tl tm 4', 'Rb tm tr 3', 'Va tl ml 24', 'Ia mm tm 4', 'Rc tr mr 1', 'Rd ml mm 2', 'Re mm mr 2',
         'Rf ml bl 1', 'Vm mm z 0', 'Rg z 0 1', 'Vb mr br 9', 'Ib bl 0 2', 'Rh 0 br 4'],
    39: ['Va a 0 10', 'Ra a b 4', 'Ha c b Vm 2', 'Vm c z 0', 'Rb z 0 6', 'Rc c d 2', 'Vb d 0 12'],
    40: ['Va s 0 30', 'Ra s t 2k', 'Rb t l 6k', 'Rc t r 6k', 'Rd l r 2k', 'Re l 0 4k', 'Rf r 0 4k'],
    41: ['Ra a c 10', 'Rb a m 2', 'Va m c 6', 'Rc x m 1', 'Vb x 0 8', 'Rd a 0 4', 'Re c 0 5'],
    42: ['Va tl 0 12', 'Ra tl t1 20', 'Rb t1 0 30', 'Rc t1 t2 30', 'Rd t2 b2 40', 'Re t2 tr 10', 'Vb b2 tr 6',
         'Vc 0 b2 8'],
    43: ['Va tl m 80', 'Vb m 0 80', 'Ra tl tr 20', 'Rb m c 20', 'Rc c tr 30', 'Rd c br 30', 'Re tr br 30',
         'Rf 0 br 20'],
    44: ['Va tl tm 6', 'Ra tl ml 2', 'Rb ml 0 5', 'Rc ml mm 1', 'Rd tm mm 4', 'Ia 0 mm 3', 'Vb tm 0 12'],
    45: ['Ra a t 4', 'Rb t c 8', 'Ia m t 4', 'Rc a m 2', 'Rd m c 6', 'Va a 0 30', 'Re m 0 3', 'Rf c 0 1'],
    46: ['Va a 0 12', 'Ra a b 3', 'Rb b 0 8', 'Rc b c 6', 'Ea c 0 a b 2'],
    48: ['Va a 0 12', 'Ra a c 3k', 'Rb a n1 4k', 'Rc n1 n2 2k', 'Rd n2 c 5k', 'Re n1 x 1k', 'Vb x 0 8',
         'Rf n2 0 10k', 'Vc 0 c 6'],
    49: ['Ra l r 3', 'Rb l vo 1', 'Rc vo r 2', 'Vm l z 0', 'Rd z 0 2', 'Fa 0 vo Vm 2', 'Va r 0 16'],
    52: ['Va t 0 12', 'Ra t mm 2', 'Rb t mr 8', 'Ia mm mr 3', 'Rc mm 0 4', 'Ea mr 0 t mm 2'],
    53: ['Ra a c 2k', 'Rb a m2 6k', 'Rc m2 c 8k', 'Rd m2 m3 8k', 'Re a m3 1k', 'Rf m3 0 4k', 'Ia 0 c 3m',
         'Va a 0 12', 'Rg m3 0 3k'],
    54: ['Va a 0 12', 'Ra a t1 1k', 'Rb t1 x 1k', 'Vb x 0 10', 'Rc t1 t2 1k', 'Rd t2 0 1k', 'Re t2 tr 1k',
         'Vc 0 tr 12'],
    55: ['Va tl tr 10', 'Ia bl tl 4', 'Ra tr 0 2', 'Vb bl 0 8', 'Rb x tl 6', 'Rc x bl 12', 'Rd x 0 4',
         'Ib tr x 1'],
    56: ['Va a 0 12', 'Ra a r 2', 'Rb a m 2', 'Rc m r 2', 'Rd m 0 2', 'Re r 0 2'],
    57: ['Va t 0 100', f'Ra t n {s.problema_3_57()["R [kΩ]"] * 1e3!r}', 'Rb t n 3k', 'Rc n 0 4k'],
    60: ['Vm l z 0', 'Ra z 0 1', 'Fa l r Vm 0.5', 'Rb l m 4', 'Va m 0 10', 'Rc m r 8', 'Rd r 0 2'],
    61: ['Ia 0 a 1', 'Ra a 0 30', 'Rb a b 20', 'Ea 0 b a 0 5', 'Rc b c 10', 'Rd c 0 40'],
    62: ['Va a 0 100', 'Vm a y 0', 'Ra y t1 4k', 'Ia 0 t1 4m', 'Rb t1 t2 8k', 'Fa t2 0 Vm 2', 'Rc t2 t3 2k',
         'Vb t3 0 40'],
    63: ['Va s 0 50', 'Vm s y 0', 'Ra y t 10', 'Ia n t 3', 'Ga n t n 0 0.25', 'Rb n 0 2', 'Rc t u 5',
         'Ha u 0 Vm 4'],
    64: ['Va s 0 100', 'Ra s a 50', 'Rb a b 10', 'Vm a y 0', 'Rc y m 10', 'Ha b m Vm 4', 'Rd b 0 40',
         'Ga m 0 a b 0.2', 'Ia 0 m 2'],
    65: ['Va x l 6', 'Ra x tm 3', 'Rb tm y 4', 'Vb r y 10', 'Rc tm m 2', 'Rd l a 1', 'Re a m 1', 'Rf m b 1',
         'Rg b r 1', 'Rh l p 5', 'Vc p 0 12', 'Ri a 0 6', 'Rj b 0 8', 'Rk r q 6', 'Vd 0 q 9'],
    66: ['Ra tl tm 10', 'Rb tm tr 10', 'Rc tl x 8', 'Va x l 12', 'Rd tm y 4', 'Vb y m 24', 'Re tr z 8',
         'Vc z r 40', 'Rf l a 6', 'Rg a m 2', 'Rh m b 2', 'Ri b r 6', 'Rj l u 8', 'Vd u 0 30', 'Rk a 0 4',
         'Rl b 0 4', 'Rm r w 8', 'Ve w 0 32'],
}  # fmt: skip


def test_3_38_a_3_66_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'secciones_3_4_y_3_5', CIRCUITOS_LAZO)
    assert s.problema_3_38()['Io [A]'] == aprox(v(38, 'i', 'Vm'))
    r = s.problema_3_39()
    assert (r['i1 [A]'], r['i2 [A]']) == (aprox((v(39, 'a') - v(39, 'b')) / 4), aprox((v(39, 'c') - v(39, 'd')) / 2))
    assert s.problema_3_40()['io [mA]'] == aprox(-v(40, 'i', 'Va') * 1e3)
    assert s.problema_3_41()['i [A]'] == aprox(v(41, 'x') - v(41, 'm'))
    r = s.problema_3_42()
    corrientes = [(v(42, 'tl') - v(42, 't1')) / 20, (v(42, 't1') - v(42, 't2')) / 30, (v(42, 't2') - v(42, 'tr')) / 10]
    assert [r['i1 [A]'], r['i2 [A]'], r['i3 [A]']] == aprox(corrientes)
    r = s.problema_3_43()
    assert r['vab [V]'] == aprox(v(43, 'tr') - v(43, 'br'))
    assert r['io [A]'] == aprox((v(43, 'tr') - v(43, 'br')) / 30)
    assert s.problema_3_44()['io [A]'] == aprox(v(44, 'ml') - v(44, 'mm'))
    assert s.problema_3_45()['i [A]'] == aprox(-v(45, 'i', 'Va'))
    r = s.problema_3_46()
    corrientes = [(v(46, 'a') - v(46, 'b')) / 3, (v(46, 'b') - v(46, 'c')) / 6]
    assert [r['i1 [A]'], r['i2 [A]']] == aprox(corrientes)
    assert s.problema_3_48()['i 10 kΩ [mA]'] == aprox(v(48, 'n2') / 10)
    r = s.problema_3_49()
    assert (r['vo [V]'], r['io [A]']) == (aprox(v(49, 'vo')), aprox(v(49, 'i', 'Vm')))
    r = s.problema_3_52()
    assert r['i1 [A]'] == aprox(-v(52, 'i', 'Va'))
    assert r['i2 [A]'] == aprox((v(52, 't') - v(52, 'mr')) / 8)
    assert r['i3 [A]'] == aprox(v(52, 'i', 'Ea'))
    r = s.problema_3_53()
    i5 = (v(53, 'a') - v(53, 'c')) / 2  # en mA, con kΩ
    i4 = -3.0
    esperado = [-v(53, 'i', 'Va') * 1e3, v(53, 'm3') / 4 + i4, (v(53, 'a') - v(53, 'm2')) / 6 + i5, i4, i5]
    assert [r[f'I{k} [mA]'] for k in range(1, 6)] == aprox(esperado)
    r = s.problema_3_54()
    corrientes = [v(54, 'a') - v(54, 't1'), v(54, 't1') - v(54, 't2'), v(54, 't2') - v(54, 'tr')]  # mA con 1 kΩ
    assert [r['i1 [mA]'], r['i2 [mA]'], r['i3 [mA]']] == aprox(corrientes)
    r = s.problema_3_55()
    x = v(55, 'x')
    assert [r['I1 [A]'], r['I2 [A]'], r['I3 [A]']] == aprox([(x - v(55, 'tl')) / 6, (x - v(55, 'bl')) / 12, x / 4])
    r = s.problema_3_56()
    assert (r['v1 [V]'], r['v2 [V]']) == (aprox(v(56, 'a') - v(56, 'r')), aprox(v(56, 'r')))
    r = s.problema_3_57()
    assert -v(57, 'i', 'Va') == aprox(18e-3)
    assert (r['V1 [V]'], r['V2 [V]']) == (aprox(v(57, 't') - v(57, 'n')), aprox(v(57, 'n')))
    r = s.problema_3_60()
    nl, nm, nr = v(60, 'l'), v(60, 'm'), v(60, 'r')
    esperado = [nl**2, (nl - nm) ** 2 / 4, (nm - nr) ** 2 / 8, nr**2 / 2]
    assert [r['p 1 Ω [W]'], r['p 4 Ω [W]'], r['p 8 Ω [W]'], r['p 2 Ω [W]']] == aprox(esperado)
    assert s.problema_3_61()['io/is'] == aprox(v(61, 'c') / 40)
    r = s.problema_3_62()
    corrientes = [v(62, 'i', 'Vm') * 1e3, (v(62, 't1') - v(62, 't2')) / 8, (v(62, 't2') - v(62, 't3')) / 2]
    assert [r['i1 [mA]'], r['i2 [mA]'], r['i3 [mA]']] == aprox(corrientes)
    r = s.problema_3_63()
    assert (r['vx [V]'], r['ix [A]']) == (aprox(v(63, 'n')), aprox(v(63, 'i', 'Vm')))
    r = s.problema_3_64()
    assert (r['vo [V]'], r['io [A]']) == (aprox(v(64, 'a') - v(64, 'b')), aprox(v(64, 'i', 'Vm')))
    r = s.problema_3_65()
    i1 = (v(65, 'p') - v(65, 'l')) / 5
    esperado = [
        i1, i1 - v(65, 'a') / 6, (v(65, 'r') - v(65, 'q')) / 6, (v(65, 'x') - v(65, 'tm')) / 3,
        (v(65, 'tm') - v(65, 'y')) / 4,
    ]  # fmt: skip
    assert [r[f'i{k} [A]'] for k in range(1, 6)] == aprox(esperado)
    r = s.problema_3_66()
    i3 = (v(66, 'u') - v(66, 'l')) / 8
    esperado = [
        (v(66, 'tl') - v(66, 'tm')) / 10, (v(66, 'tm') - v(66, 'tr')) / 10, i3, i3 - v(66, 'a') / 4,
        (v(66, 'r') - v(66, 'w')) / 8,
    ]  # fmt: skip
    assert [r[f'i{k} [A]'] for k in range(1, 6)] == aprox(esperado)


def test_3_58_ltk_y_simetria():
    r = s.problema_3_58()
    i1, i2, i3 = r['i1 [A]'], r['i2 [A]'], r['i3 [A]']
    assert 30 * i2 + 10 * (i2 - i3) + 10 * (i2 - i1) == aprox(0)
    assert 30 * i1 + 10 * (i1 - i2) + 120 == aprox(0)  # lazo izquierdo
    assert i3 == aprox(-i1)


def test_3_66_ecuaciones_escritas_se_cumplen():
    r = s.problema_3_66()
    i = [r[f'i{k} [A]'] for k in range(1, 6)]
    for ecuacion in r['ecuaciones'].split(', '):
        izquierda, derecha = ecuacion.replace('−', '-').split(' = ')
        terminos = re.findall(r'([+-]?)\s*(\d*)i(\d)', izquierda)
        valor = sum(float(f'{signo}{coef or 1}') * i[int(k) - 1] for signo, coef, k in terminos)
        assert valor == aprox(float(derecha))


# --- Sección 3.6: por inspección, con las tensiones de ngspice ---

CIRCUITOS_INSPECCION = {
    67: ['Ga 0 a b c 3', 'Ra a 0 10', 'Ia a c 2', 'Rb a b 4', 'Rc b 0 5', 'Rd b c 2', 'Ib 0 c 4'],
    68: ['Ia 0 a 4', 'Ra a 0 40', 'Ib b a 3', 'Rb a b 10', 'Rc b 0 20', 'Rd b c 25', 'Va c 0 24'],
    69: ['Ia 0 v1 20m', 'Ra v1 0 2k', 'Rb v1 v2 4k', 'Rc v1 v3 1k', 'Rd v2 0 2k', 'Re v2 v3 4k', 'Ib v3 v2 5m',
         'Ic 0 v3 10m'],
    70: ['Ia 0 v1 4', 'Ra v1 0 1', 'Vm v1 z 0', 'Rb z 0 0.5', 'Fa v2 v1 Vm 4', 'Rc v2 0 0.2', 'Ib v2 0 2'],
    71: ['Va a 0 10', 'Ra a m 5', 'Rb m 0 4', 'Rc a r 3', 'Rd m r 1', 'Re r y 2', 'Vb y 0 5'],
    72: ['Ra l 0 5', 'Va a l 8', 'Rb a 0 2', 'Vb b a 4', 'Rc b 0 4', 'Rd b c 1', 'Vc c 0 10', 'Re a c 4'],
    73: ['Ra tl tm 2', 'Rb tm tr 5', 'Va tl ml 6', 'Rc tm mm 3', 'Vb mm tr 4', 'Rd ml mm 4', 'Re ml bl 1',
         'Rf mm 0 1', 'Rg mm br 1', 'Vc bl 0 2', 'Vd br 0 3'],
    74: ['Ra tl t1 1', 'Rb t1 t2 2', 'Rc t2 tr 3', 'Rd t1 m 4', 'Re t2 y 5', 'Va y m 6', 'Rf ml m 6',
         'Vb tl ml 10', 'Rg ml x 7', 'Vc x 0 4', 'Rh m 0 8', 'Vd tr 0 12'],
}  # fmt: skip


def test_3_67_a_3_74_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_3_6', CIRCUITOS_INSPECCION)
    v1, v2, v3 = v(67, 'a'), v(67, 'b'), v(67, 'c')
    vo = v2 - v3
    assert s.problema_3_67()['Vo [V]'] == aprox(vo)
    assert 0.35 * v1 - 0.25 * v2 == aprox(3 * vo - 2)  # las ecuaciones escritas
    assert -0.25 * v1 + 0.95 * v2 - 0.5 * v3 == aprox(0) and -0.5 * v2 + 0.5 * v3 == aprox(6)
    assert s.problema_3_68()['Vo [V]'] == aprox(v(68, 'b'))
    r = s.problema_3_69()
    assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v(69, f'v{k}') for k in (1, 2, 3)])
    r = s.problema_3_70()
    assert (r['V1 [V]'], r['V2 [V]']) == (aprox(v(70, 'v1')), aprox(v(70, 'v2')))
    r = s.problema_3_71()
    corrientes = [-v(71, 'i', 'Va'), (v(71, 'r') - v(71, 'y')) / 2, (v(71, 'a') - v(71, 'r')) / 3]
    assert [r['i1 [A]'], r['i2 [A]'], r['i3 [A]']] == aprox(corrientes)
    r = s.problema_3_72()
    i3 = v(72, 'i', 'Vc')
    corrientes = [-v(72, 'l') / 5, v(72, 'b') / 4 + i3, i3, (v(72, 'a') - v(72, 'c')) / 4]
    assert [r[f'i{k} [A]'] for k in range(1, 5)] == aprox(corrientes)
    r = s.problema_3_73()
    corrientes = [
        (v(73, 'tl') - v(73, 'tm')) / 2, (v(73, 'tm') - v(73, 'tr')) / 5, v(73, 'bl') - v(73, 'ml'),
        v(73, 'mm') - v(73, 'br'),
    ]  # fmt: skip
    assert [r[f'i{k} [A]'] for k in range(1, 5)] == aprox(corrientes)
    R = {k: float(k) for k in range(1, 9)}
    matriz, fuentes = s.ecuaciones_3_74(R, {1: 10.0, 2: 6.0, 3: 4.0, 4: 12.0})
    i = np.linalg.solve(matriz, fuentes)
    esperado = [v(74, 'tl') - v(74, 't1'), (v(74, 't1') - v(74, 't2')) / 2, (v(74, 'x') - v(74, 'ml')) / 7]
    assert list(i[:3]) == aprox(esperado)
    assert i[3] == aprox((v(74, 't2') - v(74, 'tr')) / 3)


def test_3_74_texto_coincide_con_la_matriz():
    """Cada ecuación escrita tiene en la diagonal la suma de resistencias del lazo que arma ecuaciones_3_74."""
    r = s.problema_3_74()
    R = {k: 10.0**k for k in range(1, 9)}  # potencias de 10: cada suma identifica sus resistores
    matriz, _ = s.ecuaciones_3_74(R, {k: 0.0 for k in range(1, 5)})
    for k in range(4):
        sumandos = re.search(r'\(([^)]*)\)', r[f'lazo {k + 1}']).group(1).split(' + ')
        assert sum(R[int(x[1:])] for x in sumandos) == matriz[k][k]


# --- Sección 3.8: las netlists de la carpeta en ngspice ---


def test_3_75_a_3_83_netlists(spice):
    v = spice(AQUI / 'problema_3_75.cir')
    r = s.problema_3_75()
    assert [r['i1 [A]'], r['i2 [A]'], r['i3 [A]']] == aprox([-v['p'] / 30, (v['p'] - v['q']) / 30, v['q'] / 30])
    for n, nodos in ((76, '123'), (78, '123')):
        v = spice(AQUI / f'problema_3_{n}.cir')
        r = getattr(s, f'problema_3_{n}')()
        assert [r[f'v{k} [V]'] for k in (1, 2, 3)] == aprox([v[k] for k in nodos]), n
    v = spice(AQUI / 'problema_3_77.cir')
    r = s.problema_3_77()
    assert (r['V1 [V]'], r['V2 [V]']) == (aprox(v['1']), aprox(v['2']))
    v = spice(AQUI / 'problema_3_79.cir')
    r = s.problema_3_79()
    assert [r[f'v{k} [V]'] for k in 'abcd'] == aprox([v[k] for k in 'abcd'])
    for n in (80, 81, 82):
        v = spice(AQUI / f'problema_3_{n}.cir')
        r = getattr(s, f'problema_3_{n}')()
        assert [r[f'v{k} [V]'] for k in range(1, 5)] == aprox([v[str(k)] for k in range(1, 5)]), n
    v = spice(AQUI / 'problema_3_83.cir')
    assert s.problema_3_83()['v2 [V]'] == aprox(v['2'])


def test_3_76_3_78_3_79_netlists_copian_los_problemas_de_origen():
    assert s.problema_3_76()['v1 [V]'] == s.problema_3_27()['v1 [V]']
    assert s.problema_3_78()['v3 [V]'] == s.problema_3_20()['v3 [V]']
    assert s.problema_3_79()['va [V]'] == s.problema_3_28()['va [V]']


# --- Sección 3.9: amplificadores y transistores (transistor: VBE fija y fuente βIB) ---

CIRCUITOS_APLICACIONES = {
    84: ['Va a 0 3m', 'Ea xe 0 vo 0 0.01', 'Vm xe x 0', 'Ra x a 4k', 'Fa 0 vo Vm 50', 'Rb vo 0 20k'],
    86: ['Va s 0 30m', 'Vm s y 0', 'Ra y e 1k', 'Rb e 0 2k', 'Fa c e Vm 400', 'Rc c 0 5k'],
    87: ['Va s 0 1', 'Ra s a 2k', 'Rb a 0 500', 'Ea 0 b a 0 60', 'Rc b o 200', 'Rd o 0 400'],
    88: ['Va s 0 1', 'Ra s a 200', 'Rb a 0 100', 'Vm a y 0', 'Rc y b 2k', 'Ea b 0 o 0 0.001', 'Fa o 0 Vm 40',
         'Rd o 0 10k'],
    89: ['Va p 0 3', 'Vb q p 0.7', 'Ra q b 100k', 'Vbe b 0 0.7', 'Fc c 0 Vbe 100', 'Vc c r 15', 'Rb r 0 1k'],
    90: [f'Va s 0 {s.problema_3_90()["vs [V]"]!r}', 'Ra s b 10k', 'Vbe b e 0.7', 'Fc c e Vbe 150', 'Rb c t 1k',
         'Vc t 0 18', 'Rc e 0 500'],
    91: ['Va a 0 3', 'Ra a b 6k', 'Rb b 0 2k', 'Vbe b e 0.7', 'Fc c e Vbe 200', 'Rc t c 5k', 'Vc t 0 9',
         'Rd e 0 400'],
    92: ['Va t 0 12', 'Ra t c 5k', 'Rb c b 10k', 'Vbe b e 0.7', 'Fc c e Vbe 100', 'Rc e 0 4k'],
    93: ['Va s 0 24', 'Ra s a 4', 'Rb a 0 2', 'Rc a x 2', 'Ea b x b 0 3', 'Rd a b 1', 'Re b 0 8', 'Rf b 0 4'],
}  # fmt: skip


def test_3_84_a_3_93_spice(spice, tmp_path):
    v = correr(spice, tmp_path, 'seccion_3_9', CIRCUITOS_APLICACIONES)
    r = s.problema_3_84()
    assert (r['vo [V]'], r['Io [μA]']) == (aprox(v(84, 'vo')), aprox(v(84, 'i', 'Vm') * 1e6))
    assert s.problema_3_86()['vo [mV]'] == aprox(v(86, 'c') * 1e3)
    assert s.problema_3_87()['vo/vs'] == aprox(v(87, 'o'))
    assert s.problema_3_88()['vo/vs'] == aprox(v(88, 'o'))
    r = s.problema_3_89()
    assert (r['IB [μA]'], r['VCE [V]']) == (aprox(v(89, 'i', 'Vbe') * 1e6), aprox(v(89, 'c')))
    assert v(90, 'e') == aprox(4.0)
    r = s.problema_3_91()
    assert r['IB [μA]'] == aprox(v(91, 'i', 'Vbe') * 1e6)
    assert (r['VCE [V]'], r['vo [V]']) == (aprox(v(91, 'c') - v(91, 'e')), aprox(v(91, 'e')))
    r = s.problema_3_92()
    assert (r['IB [μA]'], r['VC [V]']) == (aprox(v(92, 'i', 'Vbe') * 1e6), aprox(v(92, 'c')))
    r = s.problema_3_93()
    assert [r['i1 [A]'], r['i2 [A]'], r['i3 [A]']] == aprox([v(93, 'a') / 2, v(93, 'b') / 8, v(93, 'b') / 4])


def test_3_85_maximo_de_potencia():
    rl = np.linspace(0.5, 40, 79001)
    p = rl / (9 + rl) ** 2
    assert rl[np.argmax(p)] == pytest.approx(s.problema_3_85()['RL [Ω]'], abs=1e-3)
