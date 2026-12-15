"""Problema 17.17 (Alexander y Sadiku, 3.ª ed., sección 17.3): paridad de cinco funciones.

Se compara f(−t) con f(t) y con −f(t) en varios instantes: igual a f(t), par; igual a −f(t), impar; ninguna
de las dos, ni par ni impar. c) cos nπt sen nπt = (1/2) sen 2nπt (se prueba con n = 3); a) y e) suman una parte
par y una impar no nulas (e^(−t) = cosh t − senh t).
"""

import sys

import numpy as np


def paridad(f):
    """'par', 'impar' o 'ninguna', comparando f(−t) con ±f(t) en 50 instantes."""
    t = np.linspace(0.1, 2.0, 50)
    if np.allclose(f(-t), f(t)):
        return 'par'
    if np.allclose(f(-t), -f(t)):
        return 'impar'
    return 'ninguna'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) 1 + t': paridad(lambda t: 1 + t),
        'b) t² − 1': paridad(lambda t: t**2 - 1),
        'c) cos nπt sen nπt': paridad(lambda t: np.cos(3 * np.pi * t) * np.sin(3 * np.pi * t)),
        'd) sen² πt': paridad(lambda t: np.sin(np.pi * t) ** 2),
        'e) e^(−t)': paridad(lambda t: np.exp(-t)),
    }


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
