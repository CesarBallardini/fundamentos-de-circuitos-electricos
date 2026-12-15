"""Problema 10.20 (Alexander y Sadiku, 3.ª ed., sección 10.2): amplitud y fase de un divisor RLC.

Figura 10.69: fuente vs = Vm sen ωt con un resistor R en serie; de la salida a tierra, L y C en paralelo, sobre
los que está vo = A sen(ωt + φ).

L ∥ C = jωL/(1 − ω²LC), y el divisor de tensión da Vo/Vs; A es el módulo de Vm·Vo/Vs y φ su ángulo (la entrada
y la salida se escriben con seno, así que φ es directamente el ángulo de Vo/Vs). Las respuestas son
expresiones: el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vo/Vs': r'$\dfrac{j\omega L}{R(1-\omega^2LC)+j\omega L}$',
        'A': r'$\dfrac{V_m\,\omega L}{\sqrt{R^2(1-\omega^2LC)^2+\omega^2L^2}}$',
        'φ': r'$90^\circ-\tan^{-1}\dfrac{\omega L}{R(1-\omega^2LC)}$',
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
