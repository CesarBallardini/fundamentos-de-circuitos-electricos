"""Problema 4.31 (Alexander y Sadiku, 3.ª ed., sección 4.4): fuente de tensión controlada por vx.

Figura 4.99: 12 V (+ en a); 3 Ω de a a b (vx); 8 Ω de b a tierra; 6 Ω de b a la fuente dependiente 2vx (+ arriba).
12 V con 3 Ω pasa a 4 A ∥ 3 Ω; 2vx con 6 Ω, a vx/3 A ∥ 6 Ω. En b: 4 + vx/3 = vb(1/3 + 1/8 + 1/6), con vb = 12 − vx.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    g = 1.0 / 3.0 + 1.0 / 8.0 + 1.0 / 6.0
    vx = (12.0 * g - 4.0) / (g + 1.0 / 3.0)
    return {'vx [V]': vx}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
