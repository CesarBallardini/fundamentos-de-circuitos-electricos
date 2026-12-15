"""Problema 18.7 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): escalones y rampa de 0 a 10.

a) 2 entre 0 y 1 y 1 entre 1 y 2; b) rampa de 0 a 10 entre 0 y 2.

Planteo: Suma de pulsos rectangulares; la rampa 5t, por partes entre 0 y 2.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F1(ω)': r'$\dfrac{2 - e^{-j\omega} - e^{-j2\omega}}{j\omega}$',
        'b) F2(ω)': r'$\dfrac{5\left[(1 + j2\omega)e^{-j2\omega} - 1\right]}{\omega^{2}}$',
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
