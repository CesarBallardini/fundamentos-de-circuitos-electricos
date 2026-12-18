"""Problema 17.81 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): rectificada de onda completa en 1 Ω.

Corriente A∣sen(πt/T)∣ (tabla 17.3) con A = 1 A en 1 Ω (P y cn escalan con A² y A; las fracciones no dependen de
A). P = Irms²·R = A²/2; cn = an/2 con an = −4A/(π(4n² − 1)); la cd aporta c0² = 4A²/π² y la armónica n, 2∣cn∣².
"""

import sys

import numpy as np


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p = 0.5  # A²/2 con A = 1 A, sobre 1 Ω
    n = np.arange(1, 5)
    cn = -2 / (np.pi * (4 * n**2 - 1))
    c0 = 2 / np.pi
    return {
        'a) P [W]': p,
        'b) c1…c4 [A]': limpio(cn),
        'c) fracción de cd': c0**2 / p,
        'd) fracción de n = 2': float(2 * cn[1] ** 2 / p),
        'cn': r'$-\dfrac{2A}{\pi(4n^2 - 1)}$, $c_0 = \dfrac{2A}{\pi}$',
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
