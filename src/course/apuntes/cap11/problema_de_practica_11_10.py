"""Problema de práctica 11.10 (Alexander y Sadiku, 3.ª ed., sección 11.5, p. 473): fp visto desde la fuente.

Figura 11.19: fuente de 40∠0° V rms (+ arriba), resistor serie de 10 Ω hasta un nodo del que bajan un inductor de
j4 Ω y, en paralelo, la rama de 8 Ω y −j6 Ω. Z = 10 + j4 ∥ (8 − j6); fp = cos(∠Z), atrasado si X > 0;
P = Vrms Irms fp. Comprobación: la suma de las potencias de los dos resistores, con el divisor de corriente.

Respuesta del libro: fp = 0.936 atrasado, P = 118 W.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = 40.0  # V rms
    ZL, Z86 = 4j, 8 - 6j  # Ω
    Zp = ZL * Z86 / (ZL + Z86)
    Z = 10 + Zp
    Ifuente = V / Z
    I86 = Ifuente * ZL / (ZL + Z86)  # divisor de corriente
    fp = Z.real / abs(Z)
    return {
        'Z [Ω]': Z,
        'fp': fp,
        'fp es': 'atrasado' if Z.imag > 0 else 'adelantado',
        'Irms [A]': abs(Ifuente),
        'P [W]': V * abs(Ifuente) * fp,
        'P de los resistores [W]': abs(Ifuente) ** 2 * 10 + abs(I86) ** 2 * 8,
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
