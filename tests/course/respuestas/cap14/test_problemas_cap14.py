"""Pruebas de los archivos sueltos de los problemas del capítulo 14 (problemas/problema_14_N.{py,m,cir}).

problema_14_N() de soluciones_cap14.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo
que imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py
y su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.

Tolerancias propias:
- Python: las soluciones buscan los máximos de |H(jω)| por sección áurea, que deja la pulsación del máximo con unas
  8 cifras (en el 14.92, 1.0000000105 por 1); los archivos sueltos la calculan como raíz de un polinomio en ω²
  (TOLERANCIA_PYTHON).
- ngspice: las mediciones de un barrido (.meas) salen con 6 cifras (5e-6) y, algunas, con la interpolación lineal
  entre puntos del barrido (TOLERANCIA_SPICE); un análisis .op o un .ac de un punto da 10 cifras (1e-6).
- Las respuestas en dB no se escalan con la unidad: cajas.spice las recibe sin ella.
- Una lista de un solo valor se imprime como un número, que la lectura de la salida devuelve como escalar: se
  espera como un arreglo de NumPy de un elemento, que pytest.approx compara igual con la lista y con el escalar.

Una respuesta que es una lista de varios valores (la respuesta en varias frecuencias) se comprueba en el .cir
elemento a elemento: ELEMENTOS da el nombre de cada uno, y «I en 1 Hz, 100 Hz, 1 kHz y 10 kHz [A]» da las claves
«I en 1 Hz [A]» … «I en 10 kHz [A]», que el .cir nombra en sus líneas `* respuesta:`.
"""

import pathlib

import numpy as np
import pytest
import soluciones_cap14 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap14' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_14_{n}.cir').exists()]

TOLERANCIA_PYTHON = {n: 1e-7 for n in (88, 91, 92, 104)}  # máximos de |H| por sección áurea
TOLERANCIA_SPICE = {}
# Los nombres de los elementos de las listas que tiene el .cir: {problema: {clave de la lista: (nombres, …)}}.
ELEMENTOS = {
    86: {'I en 1 Hz, 100 Hz, 1 kHz y 10 kHz [A]': ('I en 1 Hz', 'I en 100 Hz', 'I en 1 kHz', 'I en 10 kHz')},
    89: {
        '|Vo| en 100, 200, 500 y 1000 Hz [V]': (
            '|Vo| en 100 Hz',
            '|Vo| en 200 Hz',
            '|Vo| en 500 Hz',
            '|Vo| en 1000 Hz',
        )
    },
    95: {
        'a) f mínima y máxima [Hz]': ('a) f mínima', 'a) f máxima'),
        'b) Q en cada extremo': ('b) Q en f mínima', 'b) Q en f máxima'),
    },
}


def esperado(n):
    """Las respuestas de problema_14_N(), sin el método ni la nota (una lista de un valor, como arreglo)."""
    resultado = {k: v for k, v in getattr(s, f'problema_14_{n}')().items() if k not in ('metodo', 'nota')}
    return {k: np.array(v) if isinstance(v, list) and len(v) == 1 else v for k, v in resultado.items()}


def esperado_spice(n):
    """Las respuestas, con las claves en dB sin la unidad (un nivel en dB no se pasa a SI) y una clave por elemento
    de cada lista de ELEMENTOS."""
    respuestas = esperado(n)
    for clave, nombres in ELEMENTOS.get(n, {}).items():
        assert len(nombres) == len(respuestas[clave]), (n, clave)
        _, corchete, unidad = clave.partition(' [')
        respuestas |= {f'{nombre}{corchete}{unidad}': x for nombre, x in zip(nombres, respuestas[clave], strict=True)}
    return {k.removesuffix(' [dB]'): v for k, v in respuestas.items()}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_14_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_14_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_14_{n}.py', esperado(n), rel=TOLERANCIA_PYTHON.get(n, 1e-9))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_14_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    ruta = CARPETA / f'problema_14_{n}.cir'
    con_mediciones = '.meas' in ruta.read_text(encoding='utf-8')
    cajas.spice(ruta, esperado_spice(n), rel=TOLERANCIA_SPICE.get(n, 5e-6 if con_mediciones else 1e-6))
