"""Problema 17.68 (Alexander y Sadiku, 3.ª ed., sección 17.7): componentes de Fourier de la onda del problema 17.7.

f vale 2 en 0 < t < 2 y −1 en 2 < t < 3 (T = 3 s): a0 = 1, an = 3 sen(4nπ/3)/(nπ) y
bn = 3(1 − cos(4nπ/3))/(nπ) (problema 17.7); las armónicas múltiplos de 3 son nulas.
En la forma de .four (la de PSpice), f = cd + Σ An sen(nω0t + ψn), con ψn = φn + 90°. El .cir hace lo mismo
que el análisis de Fourier de PSpice: un .tran de varios períodos y, en el último, la cd (avg) y las integrales
an = (2/T)∫v cos nω0t dt y bn = (2/T)∫v sen nω0t dt, que son An sen ψn y An cos ψn.
"""

import sys

import numpy as np

T = 3  # período [s]
A0 = 1  # valor medio (cd)
C0 = A0


def an(n):
    """Coeficiente de cos nω0t (n ≥ 1)."""
    return 3 / (n * np.pi) * np.sin(4 * n * np.pi / 3)


def bn(n):
    """Coeficiente de sen nω0t (n ≥ 1)."""
    return 3 / (n * np.pi) * (1 - np.cos(4 * n * np.pi / 3))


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
    c = cn(np.arange(1, 7))
    amplitudes = limpio(2 * np.abs(c))
    # ángulo del seno: ψn = φn + 90°, llevado a (−180°, 180°]
    psi = limpio((np.degrees(np.angle(c)) + 90 + 180) % 360 - 180)
    return {
        'f0 [Hz]': float(1 / T),
        'cd': limpio(C0)[0],
        'A1…A6': amplitudes,
        'ψ1…ψ6 [°]': [x if a else 0.0 for a, x in zip(amplitudes, psi, strict=True)],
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
