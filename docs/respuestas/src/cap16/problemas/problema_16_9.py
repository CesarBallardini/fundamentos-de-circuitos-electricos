"""Problema 16.9 (Alexander y Sadiku, 3.ª ed., secciones 16.2 y 16.3): impedancias de entrada en s de dos redes.

a) Un inductor de 1 H en serie con un capacitor de 1 F, todo en paralelo con 2 Ω:

    Zent = 2(s + 1/s)/(2 + s + 1/s) = (2s² + 2)/(s² + 2s + 1)

b) Entre los extremos de un inductor de 1 H: el inductor en paralelo con 1 Ω en serie con [2 Ω ∥ (1/(0.5s) + 1 Ω)]:

    Zent = s ∥ [1 + 2 ∥ (2/s + 1)] = (5s² + 6s)/(3s² + 7s + 6)

Las respuestas son las dos funciones racionales, escritas con el denominador mónico.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) Zent(s) [Ω]': r'$\frac{2s^{2} + 2}{(s + 1)^{2}}$',
        'b) Zent(s) [Ω]': r'$\frac{1.667s^{2} + 2s}{s^{2} + 2.333s + 2}$',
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
