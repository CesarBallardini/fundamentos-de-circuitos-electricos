"""Problema 14.5 (Alexander y Sadiku, 3.ª ed., sección 14.2): divisores con impedancias en s.

a) Rs en serie y, a la salida, R en paralelo con L: R ∥ sL = sRL/(R + sL), y H = sRL/(RRs + sL(R + Rs)).
b) L en serie y, a la salida, R en paralelo con C: R ∥ (1/sC) = R/(1 + sRC), y H = R/(s²RLC + sL + R).
Las dos respuestas son expresiones y se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) H(s)': r'$\frac{sRL}{R R_s + sL(R + R_s)}$',
        'b) H(s)': r'$\frac{R}{s^2 RLC + sL + R}$',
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
