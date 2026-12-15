"""Problema 10.2 (Alexander y Sadiku, 3.ª ed., sección 10.2): divisor con una rama capacitiva y una inductiva.

Figura 10.51: fuente de 4∠0° V, resistor de 2 Ω en serie hasta el nodo o y, de o a tierra, −j5 Ω y j4 Ω en
paralelo; Vo es la tensión de o.

LCK en o: (4 − Vo)/2 = Vo/(−j5) + Vo/(j4).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vo = (4 / 2) / (1 / 2 + 1 / (-5j) + 1 / (4j))  # nodo o: (4 − Vo)/2 = Vo/(−j5) + Vo/(j4)
    return {
        'Vo [V]': Vo,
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
