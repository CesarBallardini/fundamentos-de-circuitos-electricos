"""Pruebas de coursetools.generar_respuestas que no cubre test_tools.py: formatos, secciones e importación."""

import sys
import types

import numpy as np
import pytest

from coursetools import generar_respuestas
from coursetools.generar_respuestas import en_linea, es_fasor, formatear, menos, pagina, respuesta


def test_menos():
    assert menos('-3 y a-b') == '−3 y a−b'
    assert menos('sin signos') == 'sin signos'


def test_es_fasor():
    assert es_fasor(1 + 1j)
    assert not es_fasor(1 + 1e-15j)  # parte imaginaria despreciable frente a la real
    # Con la parte real menor que 1, la imaginaria se compara con 1.
    assert es_fasor(1e-11j)
    assert not es_fasor(1e-13j)
    assert not es_fasor(3)
    assert not es_fasor('1+1j')
    assert es_fasor([1.0, (2.0, 3j)])
    assert es_fasor(np.array([1.0, 1j]))
    assert not es_fasor(np.array([1.0, 2.0]))
    assert not es_fasor(np.float64(2.0))


def test_formatear_otros_valores():
    assert formatear(True) == 'True'
    assert formatear('abierta') == 'abierta'
    assert formatear(float('inf')) == 'inf'
    assert formatear(float('nan')) == 'nan'
    assert formatear(12345.678) == r'$1.235\times 10^{4}$'
    assert formatear(2j) == '2∠90.00°'
    assert formatear((1, -2)) == '1, −2'
    assert formatear(None) == 'None'
    # Escalares y arreglos de NumPy, como los números de Python.
    assert formatear(np.float64(-0.5)) == '−0.5'
    assert formatear(np.int64(-3)) == '−3'
    assert formatear(np.array([2.0, 0.25])) == '2, 0.25'
    assert formatear(np.complex128(3 - 4j)) == '5∠−53.13°'


def test_en_linea():
    assert en_linea('a\nb\nc') == 'a b c'
    assert en_linea(3) == '3'


def test_respuesta_con_unidades_y_reservadas():
    resultado = {'Z [kΩ]': 3 - 4j, 'x [a': 1, 'phi [°]': -30.0, 'metodo': 'M', 'nota': 'N'}
    assert respuesta(resultado) == 'Z = 5∠−53.13° kΩ; x [a = 1; phi = −30°'
    assert respuesta({'metodo': 'sólo método'}) == ''


def test_anclas_y_rutas_de_figuras():
    assert generar_respuestas.ancla('12.22') == 'p12-22'
    assert generar_respuestas.imagen_de_figura('cap12', '12.68') == 'img/cap12/fig-12-68.png'
    assert generar_respuestas.miniaturas('cap02', '2.1', {}) == ''
    assert generar_respuestas.miniaturas('cap02', '2.1', {'2.2': ['2.68']}) == ''


def _modulo(**problemas):
    return types.SimpleNamespace(
        TITULO='Senoides', SECCIONES={'9.2, 9.3': range(1, 2), '9.4–9.6': range(2, 3)}, **problemas
    )


def test_titulos_de_secciones_y_fasores(tmp_path, monkeypatch):
    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    modulo = _modulo(
        problema_9_1=lambda: {'V [V]': 3 + 4j, 'metodo': 'Fasores.\nEn dos renglones.'},
        problema_9_2=lambda: {'I [A]': 0.5},
    )
    texto = pagina(modulo, 'cap09')
    assert texto.startswith('# Respuestas del capítulo 9: Senoides\n')
    assert '## Secciones 9.2, 9.3\n' in texto
    assert '## Secciones 9.4–9.6\n' in texto
    assert 'Las magnitudes van en unidades del SI y los fasores en forma polar (módulo∠ángulo).' in texto
    # El método va en un renglón; sin método ni nota, el bloque cierra después de la respuesta.
    assert '**9.1** — V = 5∠53.13° V\n\nFasores. En dos renglones.\n\n</div>\n' in texto
    assert '<div class="problema" id="p9-2" markdown>\n\n**9.2** — I = 0.5 A\n\n</div>\n' in texto
    assert texto.endswith('</div>\n')


def test_cargar_importa_el_modulo_con_su_carpeta_en_el_path(tmp_path, monkeypatch):
    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    monkeypatch.setattr(sys, 'path', list(sys.path))
    carpeta = tmp_path / 'src' / 'course' / 'respuestas' / 'cap02'
    carpeta.mkdir(parents=True)
    # El módulo importa otro de su carpeta, como las soluciones importan sus ayudas.
    (carpeta / 'ayuda_de_prueba_cap02.py').write_text('R = 10.0\n', encoding='utf-8')
    codigo = (
        'from ayuda_de_prueba_cap02 import R\n\n'
        "TITULO = 'Leyes básicas'\nARCHIVO = 'cap02-leyes-basicas'\nSECCIONES = {'2.2': range(1, 2)}\n\n\n"
        "def problema_2_1():\n    return {'R [Ω]': R, 'metodo': 'Ley de Ohm'}\n"
    )
    (carpeta / 'soluciones_cap02.py').write_text(codigo, encoding='utf-8')
    try:
        modulo = generar_respuestas.cargar('cap02')
    finally:
        sys.modules.pop('ayuda_de_prueba_cap02', None)
    assert modulo.__name__ == 'soluciones_cap02'
    assert modulo.ARCHIVO == 'cap02-leyes-basicas'
    assert sys.path[0] == str(carpeta)
    assert '**2.1** — R = 10 Ω\n\nLey de Ohm\n' in pagina(modulo, 'cap02')


def test_el_desarrollo_va_en_su_caja_entre_el_metodo_y_el_codigo(tmp_path, monkeypatch):
    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    base = tmp_path / 'src' / 'course' / 'respuestas' / 'cap09'
    (base / 'desarrollo').mkdir(parents=True)
    (base / 'problemas').mkdir()
    (base / 'desarrollo' / 'problema_9_1.md').write_text('*Planteo.*\n', encoding='utf-8')
    (base / 'problemas' / 'problema_9_1.py').write_text('print(5)\n', encoding='utf-8')
    modulo = _modulo(problema_9_1=lambda: {'V [V]': 5.0, 'metodo': 'Ley de Ohm.'}, problema_9_2=lambda: {'I [A]': 1.0})
    texto = pagina(modulo, 'cap09')
    assert (
        '**9.1** — V = 5 V\n\nLey de Ohm.\n\n'
        '??? note "Desarrollo del problema 9.1"\n\n'
        '    --8<-- "src/course/respuestas/cap09/desarrollo/problema_9_1.md"\n\n'
        '??? example "Código del problema 9.1"\n'
    ) in texto
    # Sin archivo de desarrollo, no hay caja; la introducción nombra la caja sólo si el capítulo tiene alguna.
    assert 'Desarrollo del problema 9.2' not in texto
    assert 'Los problemas desarrollados tienen además la caja «Desarrollo del problema»' in texto
    (base / 'desarrollo' / 'problema_9_1.md').unlink()
    assert '«Desarrollo del problema»' not in pagina(modulo, 'cap09')


def test_un_esquema_propio_va_despues_de_las_figuras_del_libro(tmp_path, monkeypatch):
    monkeypatch.setattr(generar_respuestas, 'ROOT', tmp_path)
    src = tmp_path / 'src' / 'course' / 'respuestas' / 'cap07'
    src.mkdir(parents=True)
    (src / 'figuras.json').write_text('{"7.1": ["7.81"]}', encoding='utf-8')
    (src / 'esquemas.json').write_text('{"7.1": ["esquema-problema-7-1"], "7.83": ["esquema-problema-7-83"]}')
    img = tmp_path / 'docs' / 'respuestas' / 'img' / 'cap07'
    img.mkdir(parents=True)
    for nombre in ('fig-7-81', 'esquema-problema-7-1', 'esquema-problema-7-83'):
        (img / f'{nombre}.png').write_bytes(b'')
    figuras = generar_respuestas.figuras_del_capitulo('cap07')
    assert figuras == {'7.1': ['7.81', 'esquema-problema-7-1'], '7.83': ['esquema-problema-7-83']}
    texto = generar_respuestas.miniaturas('cap07', '7.83', figuras)
    assert texto.startswith('[![Esquema del problema 7.83](img/cap07/esquema-problema-7-83.png)')
    # Sin su PNG, la página no se genera.
    (img / 'esquema-problema-7-83.png').unlink()
    with pytest.raises(FileNotFoundError, match='esquema-problema-7-83'):
        generar_respuestas.figuras_del_capitulo('cap07')
