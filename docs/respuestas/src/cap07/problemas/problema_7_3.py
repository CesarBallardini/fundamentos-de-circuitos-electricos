"""Problema 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.2): constante de tiempo de un RC con cuatro resistores.

El capacitor de 100 pF está en paralelo con la red 10 kΩ en serie con 40 kΩ ∥ (20 kΩ + 30 kΩ): RTh es esa
resistencia y τ = RTh·C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RTh = 10e3 + par(40e3, 20e3 + 30e3)
    tau = RTh * 100e-12
    return {'RTh [kΩ]': RTh / 1e3, 'τ [µs]': tau * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
