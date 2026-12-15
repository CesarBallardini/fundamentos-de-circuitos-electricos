"""Problema 1.25 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo mensual de un tostador.

Un tostador de 1.2 kW se usa 4 min por día durante 30 días, a 9 centavos el kWh. W = P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 1.2 * (4 / 60) * 30  # kWh
    return {'W [kWh]': W, 'costo [centavos]': W * 9.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
