"""Ejemplo propio 3.7 (apuntes del capítulo 3, sección 3.9): amplificador con resistor de emisor.

Transistor npn en modo activo, β = 100 y VBE = 0.7 V. Fuente VBB de 5 V de la referencia al nodo s; RB de 100 kΩ de
s a la base; RE de 1 kΩ del emisor a la referencia; RC de 2 kΩ del colector al nodo x; fuente VCC de 12 V de la
referencia a x.

Planteo: LTK en el lazo de entrada, −VBB + RB·IB + VBE + RE·(1 + β)·IB = 0; IC = βIB; VE = RE·IE;
VC = VCC − RC·IC.

Resultado de los apuntes: IB = 21.39 μA, IC = 2.139 mA, IE = 2.161 mA; VB = 2.861 V, VE = 2.161 V, VC = 7.721 V,
VCE = 5.561 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    beta = 100
    RB, RE, RC = 100e3, 1e3, 2e3
    IB = (5 - 0.7) / (RB + (1 + beta) * RE)  # lazo de entrada, A
    IC = beta * IB
    IE = (1 + beta) * IB
    VE = RE * IE
    VC = 12 - RC * IC
    return {
        'IB [μA]': IB * 1e6,
        'IC [mA]': IC * 1e3,
        'IE [mA]': IE * 1e3,
        'VB [V]': VE + 0.7,
        'VE [V]': VE,
        'VC [V]': VC,
        'VCE [V]': VC - VE,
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
