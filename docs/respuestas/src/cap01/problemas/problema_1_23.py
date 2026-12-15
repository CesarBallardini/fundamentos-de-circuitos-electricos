"""Problema 1.23 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo mensual de un calentador.

Un calentador de 1.8 kW se usa 15 min por día durante 30 días, a 10 centavos (0.10 dólares) el kWh.
W = P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    P = 1.8  # kW
    horas = 15 / 60 * 30  # h en el mes
    W = P * horas  # kWh
    return {'W [kWh]': W, 'costo [dólares]': W * 0.10}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
