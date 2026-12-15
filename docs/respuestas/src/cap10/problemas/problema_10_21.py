"""Problema 10.21 (Alexander y Sadiku, 3.ª ed., sección 10.2): un pasabajos y un pasaaltos LC.

Figura 10.70: a) R y L en serie y C en derivación, con Vo sobre C; b) R y C en serie y L en derivación, con Vo
sobre L.

Divisores de tensión: a) Vo/Vi = (1/jωC)/(R + jωL + 1/jωC) = 1/(1 − ω²LC + jωRC); b) Vo/Vi = jωL/(R + 1/jωC +
jωL) = −ω²LC/(1 − ω²LC + jωRC). Con ω = 0 y ω → ∞ quedan 1 y 0 (pasabajos) o 0 y 1 (pasaaltos); en
ω² = 1/LC se anula 1 − ω²LC y queda ∓(j/R)√(L/C). Las respuestas son expresiones y los valores límite.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Vo/Vi': r'$\dfrac{1}{1-\omega^2LC+j\omega RC}$',
        'a) ω = 0': 1,
        'a) ω → ∞': 0,
        'a) ω² = 1/LC': r'$-\dfrac{j}{R}\sqrt{L/C}$',
        'b) Vo/Vi': r'$\dfrac{-\omega^2LC}{1-\omega^2LC+j\omega RC}$',
        'b) ω = 0': 0,
        'b) ω → ∞': 1,
        'b) ω² = 1/LC': r'$\dfrac{j}{R}\sqrt{L/C}$',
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
