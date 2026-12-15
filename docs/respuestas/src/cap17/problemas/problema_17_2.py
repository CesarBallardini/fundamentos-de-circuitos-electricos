"""Problema 17.2 (Alexander y Sadiku, 3.ª ed., sección 17.2): síntesis de la onda triangular ∣t∣/π.

La serie 1/2 − (4/π²)Σ cos nt/n² (n impar) es la onda triangular de la tabla 17.3 con A = 1 y T = 2π: vale
∣t∣/π en −π < t < π. Se suman los términos hasta el orden N = 1, 5 y 25 y se compara la suma con ∣t∣/π en 2001
puntos de un período: el error máximo, en los vértices, decae como 1/N.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    t = np.linspace(-np.pi, np.pi, 2001)
    errores = []
    for orden in (1, 5, 25):
        n = np.arange(1, orden + 1)
        an = -4 / (np.pi**2 * n**2) * np.mod(n, 2)  # sólo los n impares
        suma = 0.5 + np.cos(np.outer(t, n)) @ an
        errores.append(float(np.max(np.abs(suma - np.abs(t) / np.pi))))
    return {
        'f(t)': r'$\dfrac{\lvert t\rvert}{\pi}$ en $-\pi < t < \pi$, $T = 2\pi$ s',
        'error máximo con n ≤ 1, 5, 25': errores,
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
