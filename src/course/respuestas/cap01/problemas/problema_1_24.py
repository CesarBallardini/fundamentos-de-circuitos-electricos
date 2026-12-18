"""Problema 1.24 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo de una lámpara encendida un día.

Una lámpara de 40 W encendida 24 h, a 8.5 centavos el kWh. W = P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 40.0 * 24.0 / 1000.0  # kWh
    return {'W [kWh]': W, 'costo [centavos]': W * 8.5}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
