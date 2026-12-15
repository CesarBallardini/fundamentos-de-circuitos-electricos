"""Problema 2.72 (Alexander y Sadiku, 3.ª ed., sección 2.8): un puente simétrico.

Figura 2.132: la fuente de 10 V y 1 Ω llegan al nodo Vo, del que un puente simétrico de resistores de 1 Ω, con
2 Ω en el centro, va a la referencia. Por simetría el resistor central no conduce y el puente vale 2 ∥ 2 = 1 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    r_puente = 1.0 / (1.0 / (1.0 + 1.0) + 1.0 / (1.0 + 1.0))  # el 2 Ω central no conduce
    return {'Vo [V]': 10.0 * r_puente / (1.0 + r_puente)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
