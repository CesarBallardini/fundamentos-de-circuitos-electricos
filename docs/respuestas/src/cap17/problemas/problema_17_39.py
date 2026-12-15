"""Problema 17.39 (Alexander y Sadiku, 3.ª ed., sección 17.4): cuadrada de 2.5 a 7.5 V en una escalera RC-RL.

vs vale 7.5 V en 0 < t < 1 y 2.5 V en 1 < t < 2 (T = 2 s): vs = 5 + (10/π)Σ sen(nπt)/n con n impar. La
escalera es 20 Ω en serie, 50 mF a tierra, 40 Ω en serie y 100 mH a tierra; io es la corriente de la bobina. Con el
análisis nodal en el nodo del capacitor, Io/Vs = 1/[(40 + jωL)(1 + 20jωC) + 20] = 1/(60 − 0.1ω² + j40.1ω); en cd,
io = 5/(20 + 40).
"""

import sys

import numpy as np

T = 2  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 5  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 10 / (n * np.pi) * np.mod(n, 2)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """io/vs: 20 Ω, 50 mF a tierra, 40 Ω y 100 mH a tierra."""
    return 1 / (0.1 * s**2 + 40.1 * s + 60)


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
        'vs(t) [V]': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n\ \text{impar}}\dfrac{\text{sen}\,n\pi t}{n}$',
        'io(t) [A]': r'$\dfrac{1}{12} + \displaystyle\sum_{n\ \text{impar}}\dfrac{10\,\text{sen}(n\pi t - '
        r'\theta_n)}{n\pi\sqrt{(60 - 0.1n^2\pi^2)^2 + (40.1n\pi)^2}}$, $\theta_n = \tan^{-1}'
        r'\dfrac{40.1n\pi}{60 - 0.1n^2\pi^2}$',
        'Io1, Io3, Io5 [A]': limpio(2 * salida(np.array([1, 3, 5]))),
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
