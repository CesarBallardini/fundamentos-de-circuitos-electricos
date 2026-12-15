"""Problema 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2): tensión de un capacitor con corriente senoidal.

Capacitor de 2 F recorrido por i = 6 sen 4t A, con v(0) = 1 V. v(t) = v(0) + (1/C)∫₀ᵗ i dτ =
1 + (6/(4·2))(1 − cos 4t) = 1.75 − 0.75 cos 4t V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 2.0  # F
    a = 6.0 / 4 / C  # (1/C)∫₀ᵗ 6 sen 4τ dτ = a(1 − cos 4t)
    return {'v(t) [V]': f'${1 + a:g}-{a:g}\\cos 4t$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
