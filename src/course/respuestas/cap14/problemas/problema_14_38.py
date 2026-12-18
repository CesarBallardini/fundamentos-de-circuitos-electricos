"""Problema 14.38 (Alexander y Sadiku, 3.ª ed., sección 14.6): resonancia de L en paralelo con una rama RC.

Entre los bornes, L en paralelo con la rama de C en serie con R. Y = 1/(jωL) + 1/(R + 1/jωC); igualando a cero su
parte imaginaria, R² + 1/(ω²C²) = L/C, de donde ω0 = 1/√(LC − R²C²), que existe sólo si R² < L/C. La respuesta
es una expresión y se escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'ω0': r'$\frac{1}{\sqrt{LC - R^2C^2}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
