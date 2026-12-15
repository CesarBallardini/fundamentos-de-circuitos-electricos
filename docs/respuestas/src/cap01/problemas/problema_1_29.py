"""Problema 1.29 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo de una comida.

Una cocina con cuatro hornallas de 1.2 kW, encendidas 20, 40, 15 y 45 min, y un horno de 1.8 kW encendido 30 min,
a 12 centavos el kWh. W = Σ P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    hornallas = 1.2 * (20 + 40 + 15 + 45) / 60  # kWh
    horno = 1.8 * 30 / 60  # kWh
    W = hornallas + horno
    return {'W [kWh]': W, 'costo [centavos]': W * 12.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
