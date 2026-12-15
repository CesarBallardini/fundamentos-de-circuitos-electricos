"""Problema 17.33 (Alexander y Sadiku, 3.ª ed., sección 17.4): 3 + (4/π)Σ sen(nπt)/n en 10 Ω y 2 H ∥ 1/4 F.

La tensión vs = 3 + (4/π)Σ sen(nπt)/n alimenta 10 Ω en serie con 2 H ∥ 1/4 F; vo está sobre el paralelo.
H = Zp/(10 + Zp) con Zp = j2ω/(1 − 0.5ω²): H(s) = 2s/(5s² + 2s + 10). En cd la bobina cortocircuita la salida y vo no
tiene cd. Cada armónica de la fuente es el fasor −j·4/(nπ) (un seno), y la de la salida, H(jnπ) veces ese fasor.
"""

import sys

import numpy as np

T = 2  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
C0 = 3  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return -2j / (n * np.pi)


def h(s):
    """vo/vs: 10 Ω en serie con 2 H ∥ 1/4 F."""
    return 2 * s / (5 * s**2 + 2 * s + 10)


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
        'vo(t) [V]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{8\cos(n\pi t - \theta_n)}{\sqrt{(10 - 5n^2'
        r'\pi^2)^2 + 4n^2\pi^2}}$, $\theta_n = 180^\circ - \tan^{-1}\dfrac{2n\pi}{5n^2\pi^2 - 10}$',
        'Vo1, Vo2, Vo3 [V]': limpio(2 * salida(np.arange(1, 4))),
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
