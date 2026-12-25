"""Problema de práctica 11.17 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 487): la factura de una fábrica de papel.

Demanda máxima 32 000 kW y 500 MWh en el mes, con la tarifa del ejemplo 11.17: USD 5.00 por kW de demanda, 8 centavos
por kWh los primeros 50 000 kWh y 5 centavos el resto. Comprobación: toda la energía a 5 centavos más el sobreprecio
del primer escalón.

Respuesta del libro: USD 186 500.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    D, W = 32_000.0, 500_000.0  # kW, kWh
    demanda = 5.00 * D
    energia = 0.08 * 50_000 + 0.05 * (W - 50_000)
    return {
        'cargo por demanda [USD]': demanda,
        'cargo por energía [USD]': energia,
        'costo [USD]': demanda + energia,
        'energía por el otro camino [USD]': 0.05 * W + (0.08 - 0.05) * 50_000,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
