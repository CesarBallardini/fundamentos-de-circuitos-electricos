"""Problema 17.34 (Alexander y Sadiku, 3.ª ed., sección 17.4): Σ 10/n² cos(nt + nπ/4) en un RLC serie, vo en C.

La tensión v = Σ 10/n² cos(nt + nπ/4) alimenta 2 Ω, 1 H y 0.5 F en serie; vo está sobre el capacitor. Divisor
de tensión: H = (1/(jωC))/(R + jωL + 1/(jωC)) = 2/(2 − ω² + j2ω), y cada armónica de la entrada es el fasor
(10/n²)∠(45n)°.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
C0 = 0  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 10 / n**2 * np.exp(1j * n * np.pi / 4) / 2


def h(s):
    """vo/v: 2 Ω y 1 H en serie con 0.5 F; vo sobre el capacitor."""
    return 2 / (s**2 + 2 * s + 2)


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
        'vo(t) [V]': r'$\displaystyle\sum_{n=1}^{\infty}\dfrac{20}{n^2\sqrt{n^4 + 4}}\cos\left(nt + \dfrac{n'
        r'\pi}{4} - \theta_n\right)$, $\theta_n = \tan^{-1}\dfrac{2n}{2 - n^2}$ (en el cuadrante'
        r' de $2 - n^2 + j2n$)',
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
