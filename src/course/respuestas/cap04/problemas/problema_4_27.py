"""Problema 4.27 (Alexander y Sadiku, 3.ª ed., sección 4.4): tensión del resistor de 12 Ω.

Figura 4.95: 50 V (+ arriba) con 10 Ω hasta el nodo a, del que bajan 40 Ω; 12 Ω de a a b (vx, + en a); la
fuente de 8 A entra a b; 20 Ω de b a la fuente de 40 V (+ arriba). Izquierda: 50 V con 10 Ω → 5 A ∥ 10 Ω; con el
40 Ω, 5 A ∥ 8 Ω → 40 V con 8 Ω. Derecha: 40 V con 20 Ω → 2 A ∥ 20 Ω; con los 8 A, 10 A ∥ 20 Ω → 200 V con 20 Ω.
Queda un lazo de 8 + 12 + 20 = 40 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_izquierda = (50.0 / 10.0) * (10.0 * 40.0 / (10.0 + 40.0))  # 5 A ∥ 8 Ω → 40 V con 8 Ω
    v_derecha = (40.0 / 20.0 + 8.0) * 20.0  # 10 A ∥ 20 Ω → 200 V con 20 Ω
    i = (v_izquierda - v_derecha) / (8.0 + 12.0 + 20.0)
    return {'vx [V]': 12.0 * i}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
