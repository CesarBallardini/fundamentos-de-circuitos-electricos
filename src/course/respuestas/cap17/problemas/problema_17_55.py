"""Problema 17.55 (Alexander y Sadiku, 3.ª ed., sección 17.6): seno rectificado en media onda, serie exponencial.

i = sen t en 0 < t < π y 0 en π < t < 2π. cn = (1/2π)∫sen t·e^(−jnt)dt de 0 a π = (1 + e^(−jnπ))/(2π(1 − n²))
para n ≠ ±1; para n = 1, (1/2π)∫sen t(cos t − j sen t)dt = −j/4. Las impares mayores que 1 se anulan; c0 = 1/π.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
C0 = 1 / np.pi  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return (n == 1) * (-0.25j) + (n != 1) * (1 + (-1) ** n) / (2 * np.pi * (1 - n**2 + (n == 1)))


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
        'cn': r'$\dfrac{1 + (-1)^n}{2\pi(1 - n^2)}$, $n \neq \pm 1$; $c_{\pm 1} = \mp\dfrac{j}{4}$',
        'c0': limpio(C0)[0],
        'c1…c4': limpio(cn(np.arange(1, 5))),
        'i(t)': r'$\dfrac{1}{\pi} - \dfrac{j}{4}\left(e^{jt} - e^{-jt}\right) + \displaystyle\sum_{n\ '
        r'\text{par} \neq 0}\dfrac{e^{jnt}}{\pi(1 - n^2)}$',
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
