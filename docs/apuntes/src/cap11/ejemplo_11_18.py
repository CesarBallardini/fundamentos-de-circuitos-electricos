"""Ejemplo 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 488): factura con multa por factor de potencia.

Una carga de 300 kW funciona 520 h al mes con fp 0.8. Tarifa: 6 centavos por kWh, con una multa del 0.1 % del
cargo de energía por cada centésima en que el fp quede por debajo de 0.85 (y un crédito igual por cada centésima
por encima). La multa se expresa como energía adicional.

Respuesta del libro: W = 156 000 kWh, multa equivalente a 780 kWh, costo 9406.80 USD.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    P_kW, horas, fp = 300.0, 520.0, 0.8
    W_kWh = P_kW * horas
    centesimas = round((0.85 - fp) * 100)  # positivo: por debajo de 0.85 (multa)
    multa_kWh = W_kWh * centesimas * 0.1 / 100
    return {
        'W [kWh]': W_kWh,
        'multa [kWh]': multa_kWh,
        'costo [USD]': 0.06 * (W_kWh + multa_kWh),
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
