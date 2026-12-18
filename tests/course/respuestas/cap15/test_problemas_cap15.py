"""Pruebas de los archivos sueltos de los problemas del capítulo 15 (problemas/problema_15_N.{py,m}).

problema_15_N() de soluciones_cap15.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()) y lo
que imprime el .m tienen que dar los mismos números y los mismos textos (las transformadas y las funciones del
tiempo se escriben tal cual). Ningún problema del capítulo tiene circuito, así que no hay .cir.

Cada archivo imprime después sus comprobaciones (comprobar()): F(3) por la definición y por la fórmula, polos y
residuos, la convolución en el otro orden… Python y Octave tienen que imprimir las mismas líneas, en el mismo orden
(los residuos y los polos se ordenan igual en los dos), y las claves «X por …» tienen que coincidir con X.
"""

import contextlib
import importlib.util
import io
import pathlib

import pytest
import soluciones_cap15 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap15' / 'problemas'


def esperado(n):
    """Las respuestas de problema_15_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_15_{n}')().items() if k not in ('metodo', 'nota')}


def modulo(n):
    """El archivo problema_15_N.py, importado por su ruta."""
    ruta = CARPETA / f'problema_15_{n}.py'
    spec = importlib.util.spec_from_file_location(f'suelto_cap15_problema_{n}', ruta)
    cargado = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cargado)
    return cargado


def lineas(texto):
    """[(nombre, valor)] de las líneas «nombre = valor» (el nombre termina en el último « = »)."""
    return [tuple(linea.rsplit(' = ', 1)) for linea in texto.splitlines() if ' = ' in linea]


def numero(texto):
    """Uno o varios números impresos («1.5, -2+3j»), o None si el texto no es numérico."""
    try:
        return [complex(parte.strip()) for parte in texto.split(',')]
    except ValueError:
        return None


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_15_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_15_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}
    assert not list(CARPETA.glob('*.cir'))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_15_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_15_{n}.m', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python_y_octave_imprimen_lo_mismo(n, cajas):
    salida = io.TextIOWrapper(io.BytesIO(), encoding='utf-8')
    with contextlib.redirect_stdout(salida):
        modulo(n).main()
    salida.flush()
    python = lineas(salida.buffer.getvalue().decode('utf-8'))
    octave = lineas(cajas.salida_octave(CARPETA / f'problema_15_{n}.m'))
    assert [nombre for nombre, _ in python] == [nombre for nombre, _ in octave]
    for (nombre, valor_py), (_, valor_m) in zip(python, octave, strict=True):
        if numero(valor_py) is None:
            assert valor_py == valor_m, nombre
        else:
            assert numero(valor_py) == pytest.approx(numero(valor_m), rel=1e-5, abs=1e-9), nombre


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_comprobaciones_coinciden(n):
    """Cada clave «X por …» de comprobar() da lo mismo que las demás «X por …» y que X, si X es una respuesta."""
    archivo = modulo(n)
    todo = {**archivo.resolver(), **archivo.comprobar()}
    grupos = {}
    for clave, valor in todo.items():
        if ' por ' in clave:
            grupos.setdefault(clave.split(' por ')[0], []).append(valor)
    for base, valores in grupos.items():
        if base in todo:
            valores = [todo[base], *valores]
        for valor in valores[1:]:
            assert valor == pytest.approx(valores[0], rel=1e-7, abs=1e-10), base
