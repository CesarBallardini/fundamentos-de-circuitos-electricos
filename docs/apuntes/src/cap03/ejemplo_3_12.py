"""Ejemplo 3.12 (Alexander y Sadiku, 3.ª ed., sección 3.9, p. 110): un transistor con el emisor a tierra.

Circuito de la figura 3.41: en el lazo de entrada, una fuente de 4 V y 20 kΩ hasta la base; en el de salida, una
fuente de 6 V y 100 Ω hasta el colector; el emisor está en la referencia. Transistor en modo activo, β = 50 y
VBE = 0.7 V.

Planteo del libro: LTK en el lazo de entrada, −4 + 20k·IB + VBE = 0; IC = βIB; LTK en el de salida,
−vo − 100IC + 6 = 0, y vo = VCE.

Respuesta del libro: IB = 165 μA, IC = 8.25 mA, vo = 5.175 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    beta = 50
    IB = (4 - 0.7) / 20e3  # lazo de entrada, A
    IC = beta * IB
    vo = 6 - 100 * IC  # lazo de salida
    return {
        'IB [μA]': IB * 1e6,
        'IC [mA]': IC * 1e3,
        'vo [V]': vo,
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
