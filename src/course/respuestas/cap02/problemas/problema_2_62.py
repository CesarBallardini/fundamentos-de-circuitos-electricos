"""Problema 2.62 (Alexander y Sadiku, 3.ª ed., sección 2.8): consumo anual de un sistema de tres hilos.

Figura 2.125: un sistema de tres hilos de 110 V + 110 V alimenta la carga A con 8 A y la B con 2 A, 10 horas
por día durante 365 días, a 6 centavos el kWh. p = Σ v·i; W = p·t; costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p = 110.0 * 8.0 + 110.0 * 2.0  # W
    W_kWh = p * 10.0 * 365.0 / 1e3
    return {'p [W]': p, 'W [kWh]': W_kWh, 'costo anual [USD]': W_kWh * 0.06}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
