"""Problema 17.5 (Alexander y Sadiku, 3.ª ed., sección 17.2): cuadrada asimétrica de 1 y −2, T = 2π.

z vale 1 en 0 < t < π y −2 en π < t < 2π. a0 = (1 − 2)/2 = −1/2; an = 0; bn = (1/π)[(1 − cos nπ)/n +
2(1 − cos nπ)/n] = 6/(nπ) para n impar y 0 para n par: −1/2 más una cuadrada de ±1.5.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
A0 = -0.5  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 6 / (n * np.pi) * np.mod(n, 2)


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'z(t)': r'$-\dfrac12 + \dfrac{6}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{1}{n}\,\text{sen}'
        r'\,nt$',
        'a1…a5': limpio(an(np.arange(1, 6))),
        'b1…b5': limpio(bn(np.arange(1, 6))),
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
