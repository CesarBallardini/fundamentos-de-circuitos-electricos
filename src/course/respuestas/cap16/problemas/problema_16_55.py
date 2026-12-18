"""Problema 16.55 (Alexander y Sadiku, 3.ª ed., sección 16.6): estabilidad de dos integradores en cascada.

Cada integrador inversor R–C da −1/(sRC); dos en cascada, H = 1/(sRC)² = 1/(s²R²C²). El polo doble en s = 0 hace
que la respuesta al escalón, 1/(s³R²C²), crezca como t²/(2R²C²): no es estable.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{1}{s^{2}R^{2}C^{2}}$',
        'estable': 'no: polo doble en s = 0; la respuesta al escalón crece como t²/(2R²C²)',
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
