"""Problema 10.22 (Alexander y Sadiku, 3.ª ed., sección 10.2): función de transferencia de un divisor.

Figura 10.71: fuente Vs con R1 en serie; de la salida a tierra, la rama R2 + L y el capacitor C en paralelo, con
Vo sobre C.

Z = (R2 + jωL) ∥ 1/(jωC) = (R2 + jωL)/(1 − ω²LC + jωR2C) y Vo/Vs = Z/(R1 + Z). La respuesta es una expresión:
el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vo/Vs': r'$\dfrac{R_2+j\omega L}{R_1+R_2-\omega^2LCR_1+j\omega(L+R_1R_2C)}$',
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
