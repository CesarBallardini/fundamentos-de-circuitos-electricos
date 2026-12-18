"""Problema 10.6 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente de tensión controlada por tensión.

Figura 10.55: fuente controlada 4Vx del nodo A a tierra; resistor de 20 Ω de A a B; fuente de 3∠0° A que entra en
B; inductor de j10 Ω de B a C, y resistor de 20 Ω de C a tierra, con la tensión Vx.

La corriente que baja por los 20 Ω de C, Vx/20, es la que pasa por j10 Ω, así que VB = Vx + j10·Vx/20. La LCK
en B, (4Vx − VB)/20 + 3 = Vx/20, queda con Vx como única incógnita.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    kB = 1 + 10j / 20  # VB = kB·Vx
    Vx = -3 / ((4 - kB) / 20 - 1 / 20)  # nodo B: (4Vx − kB·Vx)/20 + 3 = Vx/20
    return {
        'Vx [V]': Vx,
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
