"""Problema 17.35 (Alexander y Sadiku, 3.ª ed., sección 17.4): la onda f2 en 1 Ω + 1 H y 1 F ∥ 1 Ω.

La onda f2 del problema 17.18 (1 con pulsos de 2 en 1 < t < 2, T = 3 s) alimenta 1 Ω + 1 H en serie con
1 F ∥ 1 Ω; vo está sobre el paralelo. f2 es par respecto de t = 1.5: cd 4/3 y an = 2(−1)^n sen(nπ/3)/(nπ).
H(s) = Zp/(1 + s + Zp) con Zp = 1/(1 + s): H = 1/(s² + 2s + 2), H(0) = 1/2. Las tres primeras armónicas no nulas
son n = 1, 2 y 4 (la de n = 3 se anula porque sen π = 0).
"""

import sys

import numpy as np

T = 3  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 4 / 3  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 2 / (n * np.pi) * np.sin(n * np.pi / 3) * (-1) ** n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 0 * n


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """vo/vs: 1 Ω + 1 H en serie con 1 F ∥ 1 Ω."""
    return 1 / (s**2 + 2 * s + 2)


def salida(n):
    """Coeficientes complejos de la salida: cn(salida) = H(jnω0)·cn(entrada)."""
    return h(1j * n * W0) * cn(n)


CD_SALIDA = 0.0 if C0 == 0 else float(np.real(C0 * h(0)))  # cd de la salida, H(0)·c0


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
        'vs(t) [V]': r'$\dfrac43 + \displaystyle\sum_{n=1}^{\infty}\dfrac{2(-1)^n}{n\pi}\,\text{sen}\dfrac{n'
        r'\pi}{3}\cos\dfrac{2n\pi t}{3}$',
        'vo cd [V]': CD_SALIDA,
        'Vo1, Vo2, Vo4 [V]': limpio(2 * salida(np.array([1, 2, 4]))),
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
