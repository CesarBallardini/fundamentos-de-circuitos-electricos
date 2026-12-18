"""Problema 18.2 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): pulso triangular rectángulo.

Pulso triangular rectángulo: rampa de 0 a 1 entre t = 0 y t = 1, que cae a cero en t = 1.

Planteo: Integración por partes de t·e^(−jωt) entre 0 y 1.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'F(ω)': r'$\dfrac{(1 + j\omega)e^{-j\omega} - 1}{\omega^{2}}$',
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
