"""Ejemplo 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 19): una factura de 700 kWh con tarifa por bloques.

Un mes de 700 kWh con un cargo fijo de 12 dólares y tres bloques: los primeros 100 kWh a 0.16 dólares, los 200
siguientes a 0.10 dólares y lo que pasa de 300 kWh a 0.06 dólares. El consumo se reparte entre los bloques en orden y
cada parte se paga a su precio; el costo medio reparte la factura entre todos los kWh.

Respuesta del libro: factura de 72 dólares; costo medio de 10.2 centavos/kWh (errata: 72/700 da 10.29).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    consumo = 700.0  # kWh
    factura = 12.0  # cargo fijo, dólares
    bloques = [(100.0, 0.16), (200.0, 0.10), (math.inf, 0.06)]  # (kWh del bloque, dólares por kWh)
    resto = consumo
    for tamano, precio in bloques:
        energia = min(resto, tamano)
        factura += energia * precio
        resto -= energia
    return {'factura [USD]': factura, 'costo medio [centavos/kWh]': factura / consumo * 100}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
