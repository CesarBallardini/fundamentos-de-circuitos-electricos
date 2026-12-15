"""Problema 7.6 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de un capacitor en 2 kΩ.

24 V, una llave y 10 kΩ llegan al nodo a, con 2 kΩ y 40 µF a tierra; la llave se abre en t = 0. Antes, el
capacitor está sobre el divisor 2/(10 + 2) de 24 V; después se descarga en 2 kΩ, τ = 2 kΩ·40 µF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0 = 24.0 * 2e3 / (10e3 + 2e3)
    tau = 2e3 * 40e-6
    return {'τ [s]': tau, 'v(0+) [V]': v0, 'v(∞) [V]': 0.0, 'v(t) [V]': f'${v0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
