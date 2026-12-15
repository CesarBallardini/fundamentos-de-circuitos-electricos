"""Problema 14.96 (Alexander y Sadiku, 3.ª ed., sección 14.12): separador pasabajas de un altavoz.

Ri en serie; C1 a tierra (nodo a); L en serie; C2 y RL a tierra (la salida). Nodal: Va = Vo(1 + sL/RL + s²LC2) y
(Vi − Va)/Ri = sC1Va + Vo(1/RL + sC2). Con s = jω y separando la parte real de la imaginaria queda la expresión,
que se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(ω)': r'$\frac{R_L}{(R_i + R_L) - \omega^{2}L(R_LC_2 + R_iC_1)'
        r' + j\omega\left[L + R_iR_L(C_1 + C_2) - \omega^{2}R_iR_LLC_1C_2\right]}$',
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
