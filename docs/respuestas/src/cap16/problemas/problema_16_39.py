"""Problema 16.39 (Alexander y Sadiku, 3.ª ed., sección 16.4): no inversor con un capacitor en la realimentación.

Un amplificador no inversor con R de la salida a la entrada inversora y C de la entrada inversora a tierra. La
ganancia no inversora es 1 + Zf/Zg, con Zf = R y Zg = 1/(sC):

    H(s) = 1 + R/(1/(sC)) = 1 + sRC
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': '$1 + sRC$',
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
