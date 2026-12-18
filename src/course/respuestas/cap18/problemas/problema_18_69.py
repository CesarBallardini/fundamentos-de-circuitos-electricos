"""Problema 18.69 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): energía que pasa un pasabajas ideal.

F = 20/(4 + jω) a través de un pasabajas ideal de 2 rad/s.

Planteo: |F|² = 400/(16 + ω²); la fracción es ∫ de 0 a 2 sobre ∫ de 0 a ∞ = (¼ arctan ½)/(π/8). Nota: El filtro
ideal deja pasar 0 < |ω| < 2 rad/s.

El programa integra |F|² con quad en la banda del filtro y en todo el eje.
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""

    def modulo2(w):
        """|F(ω)|² de F = 20/(4 + jω)."""
        return 400 / (16 + w**2)

    banda = quad(modulo2, 0, 2, epsabs=1e-12, epsrel=1e-10)[0]  # el filtro deja pasar |ω| < 2 rad/s
    total = quad(modulo2, 0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    return {'fracción': banda / total}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
