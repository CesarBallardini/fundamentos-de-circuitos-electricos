"""Problema 17.16 (Alexander y Sadiku, 3.ª ed., sección 17.2): la triangular v2 a partir de la serie de v1.

v1 es la triangular de 0 a 1 con T = 2 s: v1 = 1/2 − (4/π²)Σ cos nπt/n² (n impar). La triangular v2, de ±1
con T = 4 s, es v2(t) = 2·v1((t + 1)/2) − 1 (doble amplitud, doble período, corrida un segundo y sin cd). Como
cos(nπ(t + 1)/2) = −(−1)^((n−1)/2) sen(nπt/2) para n impar: bn = 8(−1)^((n−1)/2)/(n²π²) y an = 0.
"""

import sys

import numpy as np

T = 4  # período [s]
A0 = 0  # valor medio (cd)


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 8 / (np.pi**2 * n**2) * np.mod(n, 2) * (1 - 2 * np.mod(np.floor((n - 1) / 2), 2))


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
        'v2(t) [V]': r'$\dfrac{8}{\pi^2}\displaystyle\sum_{n\ \text{impar}}\dfrac{(-1)^{(n-1)/2}}{n^2}\,'
        r'\text{sen}\dfrac{n\pi t}{2}$',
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
