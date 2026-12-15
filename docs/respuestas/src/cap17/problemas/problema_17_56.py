"""Problema 17.56 (Alexander y Sadiku, 3.ª ed., sección 17.6): 10 + Σ (cos nπt + n sen nπt)/(n² + 1), exponencial.

an = 1/(n² + 1) y bn = n/(n² + 1): cn = (an − j·bn)/2 = (1 − jn)/(2(n² + 1)) = 1/(2(1 + jn)), y
c(−n) = conj(cn), así que la misma fórmula vale para n negativo; c0 = 10.
"""

import sys

import numpy as np

T = 2  # período [s]
C0 = 10  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 1 / (2 * (1 + 1j * n))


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
        'cn': r'$\dfrac{1 - jn}{2(n^2 + 1)} = \dfrac{1}{2(1 + jn)}$, $c_0 = 10$',
        'f(t)': r'$10 + \displaystyle\sum_{n \neq 0}\dfrac{1}{2(1 + jn)}e^{jn\pi t}$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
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
