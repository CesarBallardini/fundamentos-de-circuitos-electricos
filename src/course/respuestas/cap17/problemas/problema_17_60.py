"""Problema 17.60 (Alexander y Sadiku, 3.ª ed., sección 17.6): coeficientes complejos de la onda del problema 17.24.

La onda del problema 17.24 es impar, con bn = 2(1 − 2(−1)^n)/(nπ) y a0 = an = 0: cn = −j·bn/2 =
−j(1 − 2(−1)^n)/(nπ); la fórmula vale también para n negativo.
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
        'cn': r'$-j\dfrac{1 - 2(-1)^n}{n\pi}$, $n \neq 0$; $c_0 = 0$',
        'c0': limpio(C0)[0],
        'c1…c4': limpio(cn(np.arange(1, 5))),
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
