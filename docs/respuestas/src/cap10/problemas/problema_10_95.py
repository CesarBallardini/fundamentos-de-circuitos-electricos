"""Problema 10.95 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador de Hartley.

Figura 10.136: inversor de ganancia Rf/Ri; desde su salida, L1 a tierra, C hasta el nodo X, L2 de X a tierra, y Ri
de X a la entrada −.

La red se vuelve resistiva cuando jω(L1 + L2) + 1/jωC = 0, es decir ω² = 1/[C(L1 + L2)]; allí
VX/Vo = −L2/L1, y la ganancia tiene que compensarlo: Rf/Ri ≥ L1/L2. Las respuestas son expresiones: el
programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f0': r'$\dfrac{1}{2\pi\sqrt{C(L_1+L_2)}}$',
        'condición de ganancia': r'$R_f/R_i \ge L_1/L_2$',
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
