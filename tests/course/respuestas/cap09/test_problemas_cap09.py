"""Pruebas de los archivos sueltos de los problemas del capítulo 9 (problemas/problema_9_N.{py,m,cir}).

problema_9_N() de soluciones_cap09.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.

Una respuesta que es una función del tiempo, en texto («13.75 cos 377t»), se comprueba en el .cir por su fasor
(valor pico, referencia coseno), el de la Senoide de la que soluciones_cap09.py saca ese texto.
"""

import pathlib

import pytest
import soluciones_cap09 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap09' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_9_{n}.cir').exists()]


# Las Senoides de las respuestas en texto que tienen .cir, por clave de la respuesta.
SENOIDES = {
    28: lambda: {'i(t) [A]': s._senoides_9_28()['i']},
    38: lambda: {
        f'{parte}) {x}(t) [{unidad}]': s._senoides_9_38()[f'{parte} {x}']
        for parte in 'ab'
        for x, unidad in (('i', 'A'), ('v', 'V'))
    },
    40: lambda: {
        f'{parte}) io(t) [A]': s._senoides_9_40()[w] for parte, w in zip('abc', (1.0, 5.0, 10.0), strict=True)
    },
}


def esperado(n):
    """Las respuestas de problema_9_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_9_{n}')().items() if k not in ('metodo', 'nota')}


def esperado_spice(n):
    """Las respuestas, con el fasor en lugar del texto de cada función del tiempo."""
    respuestas = esperado(n)
    senoides = SENOIDES.get(n, dict)()
    for clave, senoide in senoides.items():
        assert respuestas[clave] == senoide.texto(), (n, clave)
        respuestas[clave] = senoide.fasor
    return respuestas


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_9_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_9_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_9_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_9_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_9_{n}.cir', esperado_spice(n))
