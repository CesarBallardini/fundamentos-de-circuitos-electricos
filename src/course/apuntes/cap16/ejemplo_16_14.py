"""Ejemplo 16.14 (Alexander y Sadiku, 3.ª ed., sección 16.6, pp. 739–740): estabilidad de un filtro activo.

El filtro activo tiene H(s) = k/[s² + (4 − k)s + 1]. Un polinomio s² + bs + c tiene las dos raíces a la izquierda
si b > 0 y c > 0; como c = 1, es estable mientras b = 4 − k > 0, es decir k < 4. Con k = 4 los polos quedan sobre
el eje jω (oscila) y con k = 5 pasan al semiplano derecho.

Respuesta del libro: estable si k < 4; con k = 4, polos en ±j1; con k = 5, polos en 0.5 ± j0.866.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def polo(k):
        """El polo de parte imaginaria positiva de s² + (4 − k)s + 1."""
        return max(np.roots([1.0, 4.0 - k, 1.0]), key=lambda z: z.imag)

    k_limite = float(np.roots([-1.0, 4.0])[0])  # b = 4 − k se anula
    return {
        'k límite': k_limite,
        'Im p, k de 4 [rad/s]': float(polo(4.0).imag),
        'Re p, k de 5 [1/s]': float(polo(5.0).real),
        'Im p, k de 5 [rad/s]': float(polo(5.0).imag),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
