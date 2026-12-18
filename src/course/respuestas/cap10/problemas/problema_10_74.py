"""Problema 10.74 (Alexander y Sadiku, 3.ª ed., sección 10.7): ganancia de un inversor con ramas RC en serie.

Figura 10.117: inversor con R1 y C1 en serie en la entrada y R2 y C2 en serie en la realimentación.

Av = −(R2 + 1/jωC2)/(R1 + 1/jωC1); multiplicando arriba y abajo por jω, Av = −(C1/C2)(1 + jωR2C2)/(1 + jωR1C1),
que se evalúa en ω = 0, ω → ∞, ω = 1/R1C1 y ω = 1/R2C2. Las respuestas son expresiones: el programa las
escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Av': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j\omega R_2C_2}{1+j\omega R_1C_1}$',
        'ω = 0': r'$-C_1/C_2$',
        'ω → ∞': r'$-R_2/R_1$',
        'ω = 1/R1C1': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+jR_2C_2/R_1C_1}{1+j}$',
        'ω = 1/R2C2': r'$-\dfrac{C_1}{C_2}\cdot\dfrac{1+j}{1+jR_1C_1/R_2C_2}$',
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
