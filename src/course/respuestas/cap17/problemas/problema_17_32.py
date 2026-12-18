"""Problema 17.32 (Alexander y Sadiku, 3.ª ed., sección 17.4): corriente 1 + Σ cos(3nt)/n² en 1 Ω ∥ (2 Ω + 2 H).

La fuente de corriente is = 1 + Σ cos(3nt)/n² A alimenta 1 Ω en paralelo con la rama 2 Ω + 2 H; i es la
corriente de la bobina. Divisor de corriente, armónica por armónica: I/Is = 1/(1 + 2 + j2ω) con ω = 3n, es decir
H(s) = 1/(3 + 2s); en cd la bobina es un corto e i = 1/3 A. Los fasores son de pico, con referencia coseno.
"""

import sys

import numpy as np

T = 2 * np.pi / 3  # período [s]
W0 = 2 * np.pi / T  # frecuencia fundamental [rad/s]
C0 = 1  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 1 / (2 * n**2)


def h(s):
    """i/is: el divisor de corriente entre 1 Ω y la rama 2 Ω + 2 H."""
    return 1 / (3 + 2 * s)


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
        'i(t) [A]': r'$\dfrac13 + \displaystyle\sum_{n=1}^{\infty}\dfrac{\cos(3nt - \tan^{-1}2n)}{3n^2\sqrt{1'
        r' + 4n^2}}$',
        'I1, I2, I3 [A]': limpio(2 * salida(np.arange(1, 4))),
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
