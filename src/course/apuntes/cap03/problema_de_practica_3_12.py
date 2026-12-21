"""Problema de práctica 3.12 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 110): transistor con resistor de emisor.

Circuito de la figura 3.42: fuente de 5 V y 10 kΩ hasta la base; 500 Ω del colector a una fuente de 12 V; 200 Ω del
emisor a la referencia, con la salida vo en sus extremos. Transistor en modo activo, β = 100 y VBE = 0.7 V.

Planteo: LTK en el lazo de entrada, −5 + 10k·IB + VBE + 200·(1 + β)·IB = 0; IC = βIB; vo = 200·IE; LTK en el
de salida, VCE = 12 − 500·IC − vo.

Respuesta del libro: vo = 2.876 V, VCE = 1.984 V (errata: debe decir VCE = 2.005 V).
"""

import sys


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    beta = 100
    IB = (5 - 0.7) / (10e3 + (1 + beta) * 200)  # lazo de entrada, A
    IC = beta * IB
    vo = 200 * (1 + beta) * IB  # tensión del resistor de emisor
    VCE = 12 - 500 * IC - vo  # lazo de salida
    return {
        'IB [μA]': IB * 1e6,
        'IC [mA]': IC * 1e3,
        'vo [V]': vo,
        'VCE [V]': VCE,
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
