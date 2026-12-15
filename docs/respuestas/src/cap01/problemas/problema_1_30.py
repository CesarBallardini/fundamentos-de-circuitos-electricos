"""Problema 1.30 (Alexander y Sadiku, 3.ª ed., sección 1.7): factura mensual con tarifa escalonada.

Un consumo de 1218 kWh con un cargo fijo de 6 dólares; los primeros 250 kWh a 0.02 dólares y el resto a 0.07
dólares el kWh. Cada escalón se paga a su tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    consumo = 1218.0  # kWh
    costo = 6.0 + 0.02 * min(consumo, 250.0) + 0.07 * max(consumo - 250.0, 0.0)  # dólares
    return {'costo [dólares]': costo}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
