"""Problema 17.36 (Alexander y Sadiku, 3.ª ed., sección 17.4): diente de sierra en un lazo de 5 Ω, 1 H y 100 mF.

vs cae de 10 a 0 en cada segundo (T = 1 s, ω0 = 2π): vs = 5 + (10/π)Σ sen(2nπt)/n. La corriente del lazo es
Io = Vs·Y con Y = 1/(5 + jω + 10/(jω)) = jω/(10 − ω² + j5ω); el capacitor bloquea la cd. Cada armónica de la fuente
es el fasor −j·10/(nπ).
"""

import sys

import numpy as np

T = 1  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
A0 = 5  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 0 * n


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 10 / (n * np.pi)


def cn(n):
    """Coeficiente complejo cn = (an − j·bn)/2 (n ≥ 1)."""
    return (an(n) - 1j * bn(n)) / 2


def h(s):
    """io/vs: admitancia del lazo serie 5 Ω, 1 H, 100 mF."""
    return s / (s**2 + 5 * s + 10)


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
        'vs(t) [V]': r'$5 + \dfrac{10}{\pi}\displaystyle\sum_{n=1}^{\infty}\dfrac{\text{sen}\,2n\pi t}{n}$',
        'io(t) [A]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{20\cos(2n\pi t - \theta_n)}{\sqrt{(10 - 4n^2'
        r'\pi^2)^2 + 100n^2\pi^2}}$, $\theta_n = \tan^{-1}\dfrac{10n\pi}{10 - 4n^2\pi^2}$'
        r' (segundo cuadrante)',
        'Io1, Io2, Io3 [A]': limpio(2 * salida(np.arange(1, 4))),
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
