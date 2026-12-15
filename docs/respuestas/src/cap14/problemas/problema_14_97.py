"""Problema 14.97 (Alexander y Sadiku, 3.ª ed., sección 14.12): separador pasaaltas de un altavoz.

Ri y C1 en serie; L a tierra (nodo a); C2 en serie; RL a tierra (la salida). Nodal en los dos nodos: H(0) = 0 y
H(∞) = RL/(Ri + RL). La expresión se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{s^{3}LC_1C_2R_L}{s^{3}LC_1C_2(R_i + R_L)'
        r' + s^{2}\left[L(C_1 + C_2) + R_iR_LC_1C_2\right] + s(R_iC_1 + R_LC_2) + 1}$',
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
