"""Problema 1.28 (Alexander y Sadiku, 3.ª ed., sección 1.7): corriente y costo anual de una lámpara.

Una lámpara de 30 W a 120 V encendida todo un año de 365 días, a 12 centavos (0.12 dólares) el kWh. I = P/V,
W = P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    W = 30.0 * 365 * 24.0 / 1000.0  # kWh
    return {'a) I [A]': 30.0 / 120.0, 'W [kWh]': W, 'b) costo [dólares]': W * 0.12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
