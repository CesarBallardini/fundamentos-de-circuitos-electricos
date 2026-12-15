"""Problema 17.24 (Alexander y Sadiku, 3.ª ed., sección 17.3): rampas de 1 a 2 y de −2 a −1, impar, T = 2π.

f = 1 + t/π en 0 < t < π y t/π − 3 en π < t < 2π (T = 2π, ω0 = 1). Es impar (a0 = an = 0) sin media onda,
así que tiene armónicas pares: bn = (2/π)∫(1 + t/π)sen nt dt de 0 a π = 2(1 − 2(−1)^n)/(nπ). b) La armónica de
10 rad/s es n = 10: b10 sen 10t = −j·b10 en forma de fasor. c) y d) En t = π/2 sólo quedan los n impares, con
sen(nπ/2) = (−1)^((n−1)/2), y como f(π/2) = 3/2 resulta la serie de Leibniz de π/4.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
A0 = 0  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 2 / (n * np.pi) * (1 - 2 * (-1) ** n)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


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
        'bn': r'$\dfrac{2}{n\pi}\left[1 - 2(-1)^n\right]$ (an = 0, a0 = 0)',
        'a) a2': float(0),
        'a) b2': float(bn(2)),
        'b) ω = 10 rad/s: An∠φn': limpio(2 * cn(10))[0],
        'c) f(π/2) con n = 1…4': float(np.sum(bn(np.arange(1, 5)) * np.sin(np.arange(1, 5) * np.pi / 2))),
        'c) f(π/2) exacto': 1.5,
        'd)': r'en $t = \pi/2$: $\tfrac32 = \tfrac{6}{\pi}\left(1 - \tfrac13 + \tfrac15 - \cdots'
        r'\right)$, de donde $\tfrac{\pi}{4} = 1 - \tfrac13 + \tfrac15 - \cdots$',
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
