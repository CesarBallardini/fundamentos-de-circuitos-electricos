"""Ejemplo 6.4 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 221): la corriente de un capacitor con tensión triangular.

Un capacitor de 200 µF tiene la tensión de la figura 6.9: sube en recta de 0 a 50 V entre t = 0 y 1 s, baja a
−50 V en t = 3 s y vuelve a 0 en t = 4 s; después es nula. En cada tramo recto i = C dv/dt es C por la pendiente.

Respuesta del libro: i = 10 mA en 0 < t < 1 s, −10 mA en 1 < t < 3 s, 10 mA en 3 < t < 4 s y 0 para t > 4 s.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 200e-6  # F
    t = [0.0, 1.0, 3.0, 4.0, 5.0]  # s (de 4 a 5 s la tensión ya es nula)
    v = [0.0, 50.0, -50.0, 0.0, 0.0]  # V
    i = C * np.diff(v) / np.diff(t)  # A, constante en cada tramo
    return {
        'i en 0 < t < 1 s [mA]': float(i[0]) * 1e3,
        'i en 1 < t < 3 s [mA]': float(i[1]) * 1e3,
        'i en 3 < t < 4 s [mA]': float(i[2]) * 1e3,
        'i en t > 4 s [mA]': float(i[3]) * 1e3,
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
