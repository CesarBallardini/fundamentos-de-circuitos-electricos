"""Problema 2.63 (Alexander y Sadiku, 3.ª ed., sección 2.8): resistor en derivación de un amperímetro.

Un medidor de 100 Ω y 2 mA a plena escala debe medir 5 A con un resistor en derivación. Los dos están en
paralelo: a plena escala tienen la misma tensión, 0.2 V, y la derivación lleva el resto de la corriente.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = 2e-3 * 100.0  # tensión a plena escala, V
    i_derivacion = 5.0 - 2e-3
    return {'R derivación [Ω]': v / i_derivacion, 'p derivación [W]': v * i_derivacion}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
