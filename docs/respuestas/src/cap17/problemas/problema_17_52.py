"""Problema 17.52 (Alexander y Sadiku, 3.ª ed., sección 17.6): f = e^t en −π < t < π, serie exponencial.

cn = (1/2π)∫e^((1 − jn)t)dt de −π a π = [e^((1−jn)π) − e^(−(1−jn)π)]/(2π(1 − jn)), y con e^(∓jnπ) = (−1)^n,
cn = (−1)^n senh π/(π(1 − jn)) = (−1)^n(1 + jn) senh π/(π(1 + n²)).
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
C0 = np.sinh(np.pi) / np.pi  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return (-1) ** n * np.sinh(np.pi) * (1 + 1j * n) / (np.pi * (1 + n**2))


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
        'cn': r'$\dfrac{(-1)^n\,\text{senh}\,\pi}{\pi(1 - jn)} = \dfrac{(-1)^n(1 + jn)\,\text{senh}\,'
        r'\pi}{\pi(1 + n^2)}$',
        'c0': limpio(C0)[0],
        'c1…c3': limpio(cn(np.arange(1, 4))),
        'f(t)': r'$\dfrac{\text{senh}\,\pi}{\pi}\displaystyle\sum_{n=-\infty}^{\infty}\dfrac{(-1)^n}{1 -'
        r' jn}e^{jnt}$',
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
