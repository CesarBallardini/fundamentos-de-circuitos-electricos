"""Problema 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente en rampa.

Capacitor de 50 mF con 10 V en t = 0, recorrido por i = 4t mA. v(t) = v(0) + (1/C)∫₀ᵗ 4×10⁻³τ dτ =
10 + (4×10⁻³/(2·0.05))t².
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 50e-3  # F
    a = 4e-3 / 2 / C  # V/s², coeficiente de t²
    return {'v(t) [V]': f'${10:g}+{a:g}t^2$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
