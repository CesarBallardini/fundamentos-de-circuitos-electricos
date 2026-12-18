"""Ejemplo 6.14 (Alexander y Sadiku, 3.ª ed., sección 6.6, p. 236): un diferenciador con entrada triangular.

Figura 6.38: diferenciador con C = 0.2 µF en la entrada y R = 5 kΩ de realimentación, RC = 1 ms. La entrada es
triangular: sube de 0 a 4 V en 2 ms y baja a 0 en otros 2 ms, y se repite. vo = −RC dvi/dt es constante en cada
tramo.

Respuesta del libro: vo es una onda cuadrada: −2 V mientras la entrada sube y 2 V mientras baja (figura 6.39).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    RC = 5e3 * 0.2e-6  # s
    sube, baja = 4.0 / 2e-3, -4.0 / 2e-3  # V/s, pendientes de la entrada
    return {'vo mientras vi sube [V]': -RC * sube, 'vo mientras vi baja [V]': -RC * baja}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
