"""Problema 10.96 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador con una red RL.

Figura 10.137: un no inversor de ganancia 1 + R2/R1 tiene la entrada + en V2; la red de realimentación va de la
salida por L hasta M, de M a tierra por R, de M a V2 por R, y de V2 a tierra por L.

Con x = jωL: VM/Vo = R(R + x)/(R² + 3Rx + x²) y V2/VM = x/(R + x), de donde V2/Vo = Rx/(R² + 3Rx + x²) =
1/[3 + j(ωL/R − R/ωL)]; es real en ωL = R (f0 = R/2πL) y vale 1/3, así que la ganancia tiene que ser 3:
R2 = 2R1. Las respuestas son expresiones: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) V2/Vo': r'$\dfrac{1}{3+j(\omega L/R-R/\omega L)}$',
        'b) f0': r'$\dfrac{R}{2\pi L}$',
        'c) relación': r'$R_2 = 2R_1$',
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
