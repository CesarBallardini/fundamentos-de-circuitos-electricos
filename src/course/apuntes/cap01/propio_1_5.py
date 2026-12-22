"""Ejemplo propio 1.5 (apuntes del capítulo 1, sección 1.7): tarifa por bloques.

Cargo fijo de 8.50 dólares; los primeros 150 kWh a 0.14 dólares, los 250 siguientes a 0.11 dólares y el resto a
0.08 dólares. Un mes de 520 kWh: el consumo se reparte entre los bloques en orden; el costo medio reparte la factura
entre todos los kWh, y el kWh número 521 cuesta el precio del bloque en el que cae.

Resultado de los apuntes: factura de 66.60 dólares, costo medio de 0.1281 dólares/kWh, kWh 521 a 0.08 dólares.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    consumo = 520.0  # kWh
    factura = 8.50  # cargo fijo, dólares
    bloques = [(150.0, 0.14), (250.0, 0.11), (math.inf, 0.08)]  # (kWh del bloque, dólares por kWh)
    resto = consumo
    marginal = 0.0
    for tamano, precio in bloques:
        energia = min(resto, tamano)
        factura += energia * precio
        resto -= energia
        if energia < tamano:  # el bloque donde termina el consumo: ahí cae el kWh siguiente
            marginal = precio
            break
    return {
        'factura [USD]': factura,
        'costo medio [USD/kWh]': factura / consumo,
        'costo del kWh 521 [USD]': marginal,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
