"""Pruebas de los archivos sueltos de los problemas del capítulo 17 (problemas/problema_17_N.{py,m,cir}).

problema_17_N() de soluciones_cap17.py es la fuente de verdad: el .py (su resolver() y lo que imprime main()), lo que
imprime el .m y las líneas `* respuesta:` del .cir tienen que dar los mismos números. Cada problema tiene su .py y
su .m; el .cir, sólo si tiene un circuito cuya simulación calcula alguna de las respuestas.

Muchas respuestas de este capítulo son listas (coeficientes, fasores de cada armónica), y una línea `* respuesta:`
puede nombrar un elemento: `Re Vo1` e `Im Vo1` son las partes real e imaginaria del fasor Vo1 de la clave
'Vo1, Vo2, Vo3 [V]'; `A3` es el elemento A3 de 'A1…A5'; `A3·sen ψ3` y `A3·cos ψ3` son los coeficientes del coseno y
del seno en la forma de seno y ángulo (A sen(nω0t + ψ) = A sen ψ cos nω0t + A cos ψ sen nω0t). Los .meas de ngspice
se imprimen con seis cifras; los .tran, además, dependen del paso de tiempo: TOLERANCIA_SPICE.
"""

import math
import pathlib
import re

import pytest
import soluciones_cap17 as s

CARPETA = pathlib.Path(__file__).resolve().parents[4] / 'src' / 'course' / 'respuestas' / 'cap17' / 'problemas'
CON_CIRCUITO = [n for n in s.PROBLEMAS if (CARPETA / f'problema_17_{n}.cir').exists()]
FACTOR_SI = {'': 1.0, 'V': 1.0, 'A': 1.0, 'W': 1.0, 'Hz': 1.0, '°': 1.0, 'mA': 1e-3, 'kW': 1e3}
# (rel, abs) de cada .cir; los que no figuran usan TOLERANCIA_AC: un .ac da los fasores exactos, con seis cifras.
# La tolerancia absoluta crece con la escala de la netlist (2e-6 del mayor valor esperado): una parte imaginaria que
# debería ser nula sale, por ejemplo, con el resto de la ganancia finita del amplificador de un integrador.
TOLERANCIA_AC = (2e-5, 1e-9)
# 17.75: la integral de la fundamental de un pulso de 1 ms con paso de 10 µs queda 5e-4 por debajo.
TOLERANCIA_SPICE = {75: (1e-3, 1e-9)}


def esperado(n):
    """Las respuestas de problema_17_N(), sin el método ni la nota."""
    return {k: v for k, v in getattr(s, f'problema_17_{n}')().items() if k not in ('metodo', 'nota')}


def separar(clave):
    """'Vo1, Vo2, Vo3 [V]' da ('Vo1, Vo2, Vo3', 'V'); una clave sin unidad da (clave, '')."""
    if clave.endswith(']') and ' [' in clave:
        nombre, unidad = clave[:-1].rsplit(' [', 1)
        return nombre, unidad
    return clave, ''


def elementos(nombre):
    """Los nombres de los elementos de una clave de lista: 'A1…A5' da A1 … A5; 'I1, I2, I3', los tres."""
    rango = re.fullmatch(r'(\D+?)(\d+)…\1(\d+)', nombre)
    if rango:
        return [f'{rango[1]}{k}' for k in range(int(rango[2]), int(rango[3]) + 1)]
    return nombre.split(', ')


def buscar(elemento, respuestas):
    """(valor, factor SI) del elemento de una lista o de una clave escalar, por su nombre."""
    for clave, valor in respuestas.items():
        nombre, unidad = separar(clave)
        if nombre == elemento and not isinstance(valor, (list, str)):
            return valor, FACTOR_SI[unidad]
        if isinstance(valor, list) and elemento in elementos(nombre):
            return valor[elementos(nombre).index(elemento)], FACTOR_SI[unidad]
    raise AssertionError(f'«{elemento}» no es una respuesta ni un elemento de una lista: {list(respuestas)}')


def valor_de(nombre, respuestas):
    """El valor esperado (en SI) de un nombre de línea `* respuesta:`."""
    parte = re.fullmatch(r'(Re|Im) (\S+)', nombre)
    if parte:
        valor, factor = buscar(parte[2], respuestas)
        return (complex(valor).real if parte[1] == 'Re' else complex(valor).imag) * factor
    seno = re.fullmatch(r'(\S+)·(sen|cos) (\S+)', nombre)
    if seno:
        amplitud, factor = buscar(seno[1], respuestas)
        angulo, _ = buscar(seno[3], respuestas)
        trigonometrica = math.sin if seno[2] == 'sen' else math.cos
        return amplitud * factor * trigonometrica(math.radians(angulo))
    valor, factor = buscar(nombre, respuestas)
    return valor * factor


def test_cada_problema_tiene_sus_archivos():
    for n in s.PROBLEMAS:
        for extension in ('py', 'm'):
            assert (CARPETA / f'problema_17_{n}.{extension}').exists(), (n, extension)
    sobrantes = {p.stem for p in CARPETA.iterdir()} - {f'problema_17_{n}' for n in s.PROBLEMAS}
    assert not sobrantes - {'__pycache__'}


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_python(n, cajas):
    cajas.python(CARPETA / f'problema_17_{n}.py', esperado(n))


@pytest.mark.parametrize('n', list(s.PROBLEMAS))
def test_octave(n, cajas):
    cajas.octave(CARPETA / f'problema_17_{n}.m', esperado(n))


@pytest.mark.parametrize('n', CON_CIRCUITO)
def test_spice(n, cajas):
    rel, absoluta = TOLERANCIA_SPICE.get(n, TOLERANCIA_AC)
    respuestas = esperado(n)
    medidos = cajas.respuestas_spice(CARPETA / f'problema_17_{n}.cir')
    valores = {nombre: valor_de(nombre, respuestas) for nombre in medidos}
    absoluta = max(absoluta, 2e-6 * max(abs(v) for v in valores.values()))
    for nombre, medido in medidos.items():
        assert medido == pytest.approx(valores[nombre], rel=rel, abs=absoluta), nombre
