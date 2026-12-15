"""Problema 14.43 (Alexander y Sadiku, 3.ª ed., sección 14.6): resonancia de dos circuitos con una rama en serie.

a) C en paralelo con la rama de L en serie con R: Y = jωC + 1/(R + jωL) es real cuando
ωC(R² + ω²L²) = ωL, es decir ω0 = √(1/(LC) − R²/L²).
b) R en paralelo con la rama de C en serie con L: la rama se anula (Z = 0) en ω0 = 1/√(LC), y la entrada queda
en cortocircuito. Las dos respuestas son expresiones y se escriben como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) ω0': r'$\sqrt{\frac{1}{LC} - \frac{R^2}{L^2}}$',
        'b) ω0': r'$\frac{1}{\sqrt{LC}}$',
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
