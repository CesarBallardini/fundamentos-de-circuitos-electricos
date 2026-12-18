"""Problema 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de un capacitor al cambiar la llave.

Una fuente de 40 V con 5 kΩ carga el capacitor de 10 µF; en t = 0 la llave lo pasa a un resistor de 2 kΩ. En
régimen el capacitor no toma corriente y no cae tensión en 5 kΩ: v(0) = 40 V. Después se descarga en 2 kΩ,
τ = RC.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0 = 40.0  # V: capacitor abierto, sin caída en 5 kΩ
    tau = 2e3 * 10e-6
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
