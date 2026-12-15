"""Problema 10.36 (Alexander y Sadiku, 3.ª ed., sección 10.3): mallas con dos fuentes de corriente.

Figura 10.81: la fuente de 4∠90° A está sola en la malla 1 (I1 = j4 A) y la de 2∠0° A en la malla 3 (I3 = −2 A,
contra el sentido horario); la malla 2 tiene el inductor de j4 Ω, el capacitor de −j3 Ω, la fuente de 12∠0° V y
los dos resistores de 2 Ω que comparte con las otras mallas. Vo es la tensión del resistor de 2 Ω central.

Malla 2: −j3I2 + 12 + 2(I2 − I3) + 2(I2 − I1) = 0; Vo = 2(I1 − I2).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I1, I3 = 4j, -2.0  # las fuentes de corriente fijan las mallas 1 y 3
    I2 = (2 * I1 + 2 * I3 - 12) / (4 - 3j)  # malla 2
    Vo = 2 * (I1 - I2)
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
