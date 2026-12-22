"""Problema de práctica 1.9 (Alexander y Sadiku, 3.ª ed., sección 1.7, p. 19): costo medio de un mes de 400 kWh.

La misma tarifa del ejemplo 1.9 (cargo fijo de 12 dólares; los primeros 100 kWh a 0.16 dólares, los 200 siguientes a
0.10 dólares y lo que pasa de 300 kWh a 0.06 dólares) aplicada a un consumo de 400 kWh. El costo medio reparte la
factura entre todos los kWh.

Respuesta del libro: 13.5 centavos/kWh.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    consumo = 400.0  # kWh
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
