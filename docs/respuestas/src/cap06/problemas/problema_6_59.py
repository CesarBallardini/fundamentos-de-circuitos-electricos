"""Problema 6.59 (Alexander y Sadiku, 3.ª ed., sección 6.5): divisores inductivos de tensión y de corriente.

a) Dos inductores en serie con una fuente vs: la corriente es común, v_k = L_k di/dt con di/dt = vs/(L1 + L2).
b) Dos inductores en paralelo con una fuente is: la tensión es común, i_k = (1/L_k)∫v dτ e is = (1/Leq)∫v dτ con
Leq = L1L2/(L1 + L2), con corrientes iniciales nulas. Las respuestas son fórmulas: el programa las escribe como
texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # a) v1 = L1·di/dt con di/dt = vs/(L1 + L2); b) i1 = (1/L1)∫v dτ con ∫v dτ = Leq·is.
    return {
        'a) v1': '$v_1=\\dfrac{L_1}{L_1+L_2}v_s$',
        'a) v2': '$v_2=\\dfrac{L_2}{L_1+L_2}v_s$',
        'b) i1': '$i_1=\\dfrac{L_2}{L_1+L_2}i_s$',
        'b) i2': '$i_2=\\dfrac{L_1}{L_1+L_2}i_s$',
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
