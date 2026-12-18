"""Problema 10.23 (Alexander y Sadiku, 3.ª ed., sección 10.2): tensión de salida con una rama LC serie.

Figura 10.72: fuente Vs con R en serie; de la salida a tierra, la rama jωL + 1/(jωC) y otro capacitor 1/(jωC),
sobre el que está V.

LCK en el nodo de salida: (Vs − V)/R = jωC·V + V/(jωL + 1/jωC), con 1/(jωL + 1/jωC) = jωC/(1 − ω²LC). La
respuesta es una expresión: el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'V': r'$\dfrac{(1-\omega^2LC)\,V_s}{1-\omega^2LC+j\omega RC(2-\omega^2LC)}$',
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
