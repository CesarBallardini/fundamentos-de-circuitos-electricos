"""Ejemplo 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 487): factura con cargo por demanda.

Una fábrica consume 200 MWh en el mes con una demanda máxima de 1600 kW. Tarifa: 5 USD por kW de demanda
máxima, y la energía a 8 centavos el kWh los primeros 50 000 kWh y a 5 centavos el resto.

Respuesta del libro: 19 500 USD.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    energia_kWh, demanda_kW = 200e3, 1600.0
    cargo_demanda = 5.0 * demanda_kW
    primer_escalon = min(energia_kWh, 50e3)
    cargo_energia = 0.08 * primer_escalon + 0.05 * (energia_kWh - primer_escalon)
    return {
        'cargo por demanda [USD]': cargo_demanda,
        'cargo por energía [USD]': cargo_energia,
        'costo [USD]': cargo_demanda + cargo_energia,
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
