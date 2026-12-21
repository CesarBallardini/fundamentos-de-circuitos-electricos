"""Pruebas de coursetools.auditar_ejemplos: figura, desarrollo y caja de cada ejemplo y ejercicio."""

import json
import textwrap

import pytest

from coursetools.auditar_ejemplos import (
    Veredicto,
    auditar,
    auditar_apuntes,
    auditar_respuestas,
    falta_desarrollo,
    faltas_del_veredicto,
    main,
    pasos,
    pestanas,
    secciones_de_apuntes,
    sin_numerar,
)

DESARROLLO = '*Planteo.*\nUna malla.\n\n*Ecuaciones.*\n$$v = iR$$\n\n*Solución.*\n10 V.\n\n*Verificación.*\nBalance.\n'
CAJA = textwrap.dedent("""\
    ??? example "Código del ejemplo 99.1"

        === "SPICE (Interactivo)"

            ```spice
            --8<-- "src/course/apuntes/cap99/ejemplo_99_1.cir"
            ```

        === "Python"

            ```python title="ejemplo_99_1.py"
            --8<-- "src/course/apuntes/cap99/ejemplo_99_1.py"
            ```

        === "Octave"

            ```matlab title="ejemplo_99_1.m"
            --8<-- "src/course/apuntes/cap99/ejemplo_99_1.m"
            ```
""")
FIGURA = '![Figura 99.1: una malla](img/cap99/fig-99-1.png)\n'


def veredicto(circuito: bool | None = True, spice: bool | None = True, motivo: str = '') -> Veredicto:
    return Veredicto(circuito=circuito, spice=spice, motivo=motivo)


def apuntes(tmp_path, pagina: str, inventario: dict[str, Veredicto]):
    (tmp_path / 'docs' / 'apuntes').mkdir(parents=True, exist_ok=True)
    (tmp_path / 'docs' / 'apuntes' / 'cap99-prueba.md').write_text(pagina, encoding='utf-8')
    carpeta = tmp_path / 'src' / 'course' / 'apuntes' / 'cap99'
    carpeta.mkdir(parents=True, exist_ok=True)
    (carpeta / 'inventario.json').write_text(json.dumps(inventario), encoding='utf-8')
    return {r.clave: r for r in auditar_apuntes(tmp_path, 'cap99')}


# --- El sitio real ---


def test_cada_item_del_sitio_esta_en_el_inventario_y_los_revisados_estan_completos():
    faltas = [f'{r.capitulo} {r.clave}: ' + '; '.join(r.faltas) for r in auditar() if r.faltas]
    assert not faltas, '\n'.join(faltas[:40])


def test_main_sobre_el_sitio(capsys):
    assert main([]) == 0
    salida = capsys.readouterr().out
    assert 'ejemplo ' in salida
    assert 'problema ' in salida


# --- Partes del análisis ---


def test_pasos_acepta_cursiva_y_negrita_al_principio_del_renglon():
    texto = '*Planteo.*\nx\n\n**Ecuaciones.**\ny\n\n*Solución.* Con Cramer.\n\nTexto con *énfasis.* al medio.\n'
    assert pasos(texto) == ['Planteo', 'Ecuaciones', 'Solución']


@pytest.mark.parametrize(
    ('texto', 'falta'),
    [
        (DESARROLLO, ''),
        ('*Planteo.*\n\n*Norton y verificación.*\n', 'desarrollo: 2 pasos rotulados (hacen falta 3)'),
        ('*Planteo.*\n\n*Ecuaciones.*\n\n*Solución.*\n', 'desarrollo: sin un paso de verificación o comprobación'),
        ('*Impedancia.*\n\n*Tensión.*\n\n*Norton y verificación.*\n', ''),
        ('*A.*\n\n*B.*\n\n*Validación a mano.*\n', ''),
    ],
)
def test_falta_desarrollo(texto, falta):
    assert falta_desarrollo(texto) == falta


def test_pestanas_de_la_caja():
    assert pestanas(CAJA) == {'spice', 'python', 'octave'}
    assert pestanas(CAJA.replace('=== "SPICE (Interactivo)"', '=== "Otra"')) == {'python', 'octave'}
    assert pestanas('=== "Python"\n') == set()  # fuera de una caja «Código del …» no cuenta


def test_un_problema_de_practica_cierra_la_seccion_de_su_ejemplo():
    pagina = (
        '## Tema\n\n### Ejemplo 99.1 del libro: una malla\n\nTexto.\n\n'
        '#### Problema de práctica 99.1: otra malla\n\n' + FIGURA + '\n### Ejemplo propio 99.2: algo\n\nMás.\n'
        '\n### Ejemplo 99.1 del libro en ngspice\n\nSimulación.\n'
    )
    secciones = secciones_de_apuntes(pagina)
    assert list(secciones) == ['ejemplo 99.1', 'práctica 99.1', 'propio 99.2']
    assert 'fig-99-1' not in secciones['ejemplo 99.1']
    assert 'Simulación' in secciones['ejemplo 99.1']
    assert 'fig-99-1' in secciones['práctica 99.1']


@pytest.mark.parametrize(
    ('v', 'faltas'),
    [
        (veredicto(), []),
        (veredicto(None, None), []),
        (veredicto(False, False), []),
        (veredicto(False, True), ['veredicto: spice sin circuito']),
        (veredicto(True, False), ['veredicto: circuito sin SPICE y sin motivo']),
        (veredicto(True, False, 'pide un diseño simbólico'), []),
        (veredicto(True, None), ['veredicto a medias: circuito y spice van juntos']),
    ],
)
def test_faltas_del_veredicto(v, faltas):
    assert faltas_del_veredicto(v) == faltas


# --- Apuntes ---


def test_un_ejemplo_completo_no_tiene_faltas(tmp_path):
    pagina = f'### Ejemplo 99.1 del libro: una malla\n\n{FIGURA}\n{DESARROLLO}\n{CAJA}'
    r = apuntes(tmp_path, pagina, {'ejemplo 99.1': veredicto()})
    assert r['ejemplo 99.1'].decidido
    assert r['ejemplo 99.1'].faltas == []


def test_faltas_de_un_ejemplo_con_circuito(tmp_path):
    caja_sin_spice = CAJA.replace('=== "SPICE (Interactivo)"', '=== "Otra"')
    pagina = f'### Ejemplo 99.1 del libro: una malla\n\n*Planteo.*\nx\n\n{caja_sin_spice}'
    r = apuntes(tmp_path, pagina, {'ejemplo 99.1': veredicto()})
    assert r['ejemplo 99.1'].faltas == [
        'desarrollo: 1 pasos rotulados (hacen falta 3)',
        'caja: sin spice',
        'sin figura del circuito',
    ]


def test_sin_circuito_no_se_piden_figura_ni_spice_pero_si_python_y_octave(tmp_path):
    pagina = f'### Ejemplo 99.1 del libro: una carga\n\n{DESARROLLO}\n'
    r = apuntes(tmp_path, pagina, {'ejemplo 99.1': veredicto(False, False)})
    assert r['ejemplo 99.1'].faltas == ['caja: sin python', 'caja: sin octave']


def test_un_item_sin_veredicto_no_exige_nada_ni_estar_en_la_pagina(tmp_path):
    pagina = '### Ejemplo 99.1 del libro: una malla\n\nSólo texto.\n'
    r = apuntes(tmp_path, pagina, {'ejemplo 99.1': veredicto(None, None), 'práctica 99.1': veredicto(None, None)})
    assert not r['ejemplo 99.1'].decidido
    assert r['ejemplo 99.1'].faltas == []
    assert r['práctica 99.1'].faltas == []


def test_un_item_revisado_tiene_que_estar_en_la_pagina(tmp_path):
    r = apuntes(tmp_path, '# Nada\n', {'práctica 99.1': veredicto(False, False)})
    assert r['práctica 99.1'].faltas == ['no está en los apuntes']


def test_un_item_de_la_pagina_sin_inventario(tmp_path):
    r = apuntes(tmp_path, '### Ejemplo propio 99.3: algo\n\nTexto.\n', {})
    assert r['propio 99.3'].faltas == ['no está en el inventario']


# --- Respuestas ---


def respuestas(tmp_path, veredictos: dict[str, Veredicto], figuras: dict[str, list[str]] | None = None):
    (tmp_path / 'docs' / 'respuestas').mkdir(parents=True)
    bloques = ''.join(f'<div class="problema" id="p99-{n}" markdown>\n\n**99.{n}** — x\n\n</div>\n' for n in (1, 2))
    (tmp_path / 'docs' / 'respuestas' / 'cap99-prueba.md').write_text(bloques, encoding='utf-8')
    base = tmp_path / 'src' / 'course' / 'respuestas' / 'cap99'
    (base / 'desarrollo').mkdir(parents=True)
    (base / 'problemas').mkdir()
    (base / 'inventario.json').write_text(json.dumps(veredictos), encoding='utf-8')
    if figuras is not None:
        (base / 'figuras.json').write_text(json.dumps(figuras), encoding='utf-8')
    return base


def test_un_problema_completo(tmp_path):
    base = respuestas(tmp_path, {'99.1': veredicto(), '99.2': veredicto(None, None)}, {'99.1': ['99.40']})
    (base / 'desarrollo' / 'problema_99_1.md').write_text(DESARROLLO, encoding='utf-8')
    for extension in ('py', 'm', 'cir'):
        (base / 'problemas' / f'problema_99_1.{extension}').write_text('x\n', encoding='utf-8')
    assert [(r.clave, r.faltas) for r in auditar_respuestas(tmp_path, 'cap99')] == [('99.1', []), ('99.2', [])]


def test_faltas_de_un_problema(tmp_path):
    base = respuestas(
        tmp_path, {'99.1': veredicto(), '99.2': veredicto(False, False), '99.3': veredicto(False, False)}
    )
    (base / 'problemas' / 'problema_99_1.py').write_text('x\n', encoding='utf-8')
    (base / 'desarrollo' / 'problema_99_2.md').write_text('*Planteo.*\n', encoding='utf-8')
    faltas = {r.clave: r.faltas for r in auditar_respuestas(tmp_path, 'cap99')}
    assert faltas['99.1'] == [
        'sin desarrollo (src/course/respuestas/cap99/desarrollo/problema_99_1.md)',
        'caja: sin problema_99_1.m',
        'caja: sin problema_99_1.cir',
        'sin figura del circuito (figuras.json o esquemas.json)',
    ]
    assert faltas['99.2'] == [
        'desarrollo: 1 pasos rotulados (hacen falta 3)',
        'caja: sin problema_99_2.py',
        'caja: sin problema_99_2.m',
    ]
    assert faltas['99.3'] == ['no está en la página de respuestas']


def test_un_problema_de_la_pagina_sin_inventario(tmp_path):
    respuestas(tmp_path, {'99.1': veredicto(None, None)})
    assert [(r.clave, r.faltas) for r in auditar_respuestas(tmp_path, 'cap99')] == [
        ('99.2', ['no está en el inventario']),
        ('99.1', []),
    ]


def test_un_esquema_propio_cuenta_como_figura(tmp_path):
    base = respuestas(tmp_path, {'99.1': veredicto(True, False, 'pide un diseño')})
    (base / 'esquemas.json').write_text('{"99.1": ["esquema-problema-99-1"]}', encoding='utf-8')
    (base / 'desarrollo' / 'problema_99_1.md').write_text(DESARROLLO, encoding='utf-8')
    for extension in ('py', 'm'):
        (base / 'problemas' / f'problema_99_1.{extension}').write_text('x\n', encoding='utf-8')
    assert [r.faltas for r in auditar_respuestas(tmp_path, 'cap99') if r.clave == '99.1'] == [[]]


def test_los_propios_sin_numero_se_cuentan_aparte(tmp_path):
    r = apuntes(tmp_path, '### Ejemplo: una red\n\nTexto.\n\n### Ejemplo: otra\n\n### Ejemplo propio 99.1: x\n', {})
    assert list(r) == ['propio 99.1']
    assert sin_numerar(tmp_path, ['cap99']) == {'cap99': 2}
