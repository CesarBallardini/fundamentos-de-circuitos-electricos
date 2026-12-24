"""Pruebas de los archivos sueltos de los problemas del capítulo 10 (problemas/problema_10_N.{py,m,cir}).

problema_10_N() de soluciones_cap10.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo
que imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números (los fasores, como números
complejos) y los mismos textos (las funciones del tiempo y las expresiones). Cada problema tiene su .py y su .m; el
.cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.

Una respuesta que es una suma de senoides de varias pulsaciones (superposición) se comprueba en el .cir término a
término: «io(t) [A]» da las claves «io(t) w0 [A]» (el término de continua) e «io(t) w4 [A]» (el fasor del término
de 4 rad/s), que el .cir calcula con una copia del circuito por pulsación.
"""

import pathlib

import pytest
import soluciones_cap10 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap10' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_10_{n}.cir').exists()]
# Tolerancia de ngspice donde no alcanza la de las cajas (1e-6).
# 10.91, 10.92 y 10.94: ngspice imprime los resultados de .meas con 6 cifras.
REL_SPICE = {91: 1e-5, 92: 1e-5, 94: 1e-5}
# Las sumas de senoides de las respuestas en texto que tienen .cir: {problema: (clave, nombre de la Suma)}.
SUMAS = {
    40: ('io(t) [A]', 'io'),
    41: ('vo(t) [V]', 'vo'),
    44: ('vx(t) [V]', 'vx'),
    45: ('i(t) [A]', 'i'),
    46: ('vo(t) [V]', 'vo'),
    47: ('io(t) [A]', 'io'),
    48: ('io(t) [mA]', 'io'),
}
# Las funciones del tiempo de una sola pulsación que tienen .cir: {problema: {clave: nombre de la Senoide}}; el .cir
# da su fasor (valor pico, referencia coseno), como en test_problemas_cap09.py.
SENOIDES = {
    88: {'vo(t) [V]': 'vo', 'io(t) [A]': 'io'},
}


def esperado(n):
    """Las respuestas de problema_10_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_10_{n}')().items() if k not in ('metodo', 'nota')}


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_10_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_10_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


def esperado_spice(n):
    """Las respuestas, más una clave por término de cada suma de senoides, y el fasor de cada senoide sola."""
    respuestas = esperado(n)
    if n in SUMAS:
        clave, nombre = SUMAS[n]
        suma = s.senoides(n)[nombre]
        assert respuestas[clave] == suma.texto(), (n, clave)
        magnitud, unidad = clave.removesuffix(']').split(' [')
        respuestas[f'{magnitud} w0 [{unidad}]'] = suma.constante
        respuestas |= {f'{magnitud} w{x.omega:g} [{unidad}]': x.fasor for x in suma.terminos}
    for clave, nombre in SENOIDES.get(n, {}).items():
        senoide = s.senoides(n)[nombre]
        assert respuestas[clave] == senoide.texto(), (n, clave)
        respuestas[clave] = senoide.fasor
    return respuestas


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_10_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_10_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    cajas.spice(CARPETA / f'problema_10_{n}.cir', esperado_spice(n), rel=REL_SPICE.get(n, 1e-6))
