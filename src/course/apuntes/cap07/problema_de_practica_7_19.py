"""Problema de práctica 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 295): el retraso de una alarma.

Figura 7.74: una batería de 9 V carga, por un resistor de 10 kΩ y el interruptor S, el capacitor de 80 µF; en
paralelo con el capacitor está la serie del resistor variable R (de 0 a 6 kΩ) y la alarma, de 4 kΩ, que se activa
cuando su corriente supera 120 µA. El capacitor parte descargado.

Planteo: la corriente de la alarma es vC/(R + 4 kΩ); el capacitor ve el Thevenin de la batería con el divisor
(10 kΩ y R + 4 kΩ), y la corriente crece como 9/(14 kΩ + R) · (1 − e^(−t/τ)), con τ = [10 kΩ ∥ (R + 4 kΩ)] · 80 µF.

Respuesta del libro: entre 47.23 ms y 124 ms.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """El retraso con los dos extremos del resistor variable, con la unidad en la clave."""
    C, umbral = 80e-6, 120e-6
    resultado = {}
    for nombre, R in (('R nulo', 0.0), ('R de 6 kΩ', 6e3)):
        tau = par(10e3, R + 4e3) * C
        i_final = 9.0 / (10e3 + R + 4e3)
        resultado[f'τ con {nombre} [ms]'] = tau * 1e3
        resultado[f'i final con {nombre} [µA]'] = i_final * 1e6
        resultado[f't con {nombre} [ms]'] = -tau * math.log(1.0 - umbral / i_final) * 1e3
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
