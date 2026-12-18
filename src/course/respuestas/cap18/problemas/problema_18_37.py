"""Problema 18.37 (Alexander y Sadiku, 3.ª ed., sección 18.4): función de transferencia de un divisor de corriente.

Fuente de corriente sobre 2 Ω, 1 H y 4 Ω en paralelo; io es la corriente del resistor de 4 Ω.

Planteo: Divisor de corriente: Io = Is·(1/4)/(1/2 + 1/jω + 1/4).

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'Io/Is': r'$\dfrac{j\omega}{4 + j3\omega}$',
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
