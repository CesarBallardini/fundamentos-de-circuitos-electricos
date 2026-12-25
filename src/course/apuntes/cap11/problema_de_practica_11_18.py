"""Problema de práctica 11.18 (Alexander y Sadiku, 3.ª ed., sección 11.9, p. 488): un horno de inducción.

Horno de 800 kW con fp 0.88, 20 h por día durante 26 días, con la tarifa del ejemplo 11.18: 6 centavos por kWh y un
crédito del 0.1 % del cargo de energía por cada 0.01 en que el fp supera 0.85 (aquí, 3 centésimas: 0.3 %).
Comprobación: el cargo de energía sin crédito menos el crédito en dólares.

Respuesta del libro: USD 24 885.12.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    P, horas, dias, fp, precio = 800.0, 20, 26, 0.88, 0.06  # kW, h/día, días, —, USD/kWh
    W = P * horas * dias
    n = round((fp - 0.85) / 0.01)
    credito = W * n * 0.1 / 100
    return {
        'W [kWh]': W,
        'centésimas sobre 0.85': n,
        'crédito [kWh]': credito,
        'costo [USD]': precio * (W - credito),
        'costo por el otro camino [USD]': precio * W - precio * W * n * 0.1 / 100,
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
