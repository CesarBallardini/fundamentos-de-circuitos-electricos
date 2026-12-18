"""Problema 18.39 (Alexander y Sadiku, 3.ª ed., sección 18.4): RL serie con una rampa descendente.

Rampa descendente de 1 V a 0 entre t = 0 y 1 s, aplicada a un RL serie de 1 kΩ y 1 mH; i es la de la malla.

Planteo: Vs = ∫ (1 − t)e^(−jωt) dt entre 0 y 1; I = Vs/(1000 + j0.001ω).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Vs(ω)': r'$\dfrac{j\omega - 1 + e^{-j\omega}}{(j\omega)^{2}}$',
        'I(ω)': r'$\dfrac{10^{3}(j\omega - 1 + e^{-j\omega})}{(j\omega)^{2}(10^{6} + j\omega)}$',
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
