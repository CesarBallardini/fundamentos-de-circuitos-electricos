"""Problema 17.57 (Alexander y Sadiku, 3.ª ed., sección 17.6): an = 6/(n³ − 2), bn = 0 y ωn = 50n en forma exponencial.

Con bn = 0, cn = c(−n) = an/2 = 3/(∣n∣³ − 2); la cd es el término n = 0 de la fórmula, a0 = 6/(0 − 2) = −3
(el enunciado la extiende a n = 0). ω0 = 50 rad/s.
"""

import sys

import numpy as np

T = 2 * np.pi / 50  # período [s]
C0 = -3  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return 3 / (n**3 - 2)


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
        'cn': r'$\dfrac{3}{\lvert n\rvert^3 - 2}$, $n \neq 0$; $c_0 = a_0 = -3$',
        'f(t)': r'$-3 + \displaystyle\sum_{n \neq 0}\dfrac{3}{\lvert n\rvert^3 - 2}e^{j50nt}$',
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
