"""Problema 11.84 (Alexander y Sadiku, 3.ª ed., sección 11.9): costo anual con cargo por demanda.

1200 MWh por año con una demanda máxima de 2.4 MVA; la tarifa cobra 30 USD por kVA de demanda al año y 4
centavos por kWh. La tarifa única que recauda el mismo importe es el costo dividido por la energía.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    energia_kWh, demanda_kVA = 1200e3, 2400.0
    costo = 30 * demanda_kVA + 0.04 * energia_kWh
    return {'a) costo anual [USD]': costo, 'b) tarifa única [USD/kWh]': costo / energia_kWh}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
