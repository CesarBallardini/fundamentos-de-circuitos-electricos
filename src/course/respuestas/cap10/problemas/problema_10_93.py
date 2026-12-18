"""Problema 10.93 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador de Colpitts.

Figura 10.135: inversor de ganancia Rf/Ri; desde su salida, C1 a tierra, L hasta el nodo X, C2 de X a tierra, y Ri
de X a la entrada −.

La red de realimentación se vuelve resistiva cuando jωL + 1/jωC1 + 1/jωC2 = 0, es decir
ω² = (C1 + C2)/(LC1C2) = 1/(LCT); allí VX/Vo = −C1/C2, y el inversor tiene que compensarlo: Rf/Ri ≥ C2/C1.
Las respuestas son expresiones: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f0': r'$\dfrac{1}{2\pi\sqrt{LC_T}},\ C_T=\dfrac{C_1C_2}{C_1+C_2}$',
        'condición de ganancia': r'$R_f/R_i \ge C_2/C_1$',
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
