"""Ejemplo 2.3 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 35): ley de Ohm instante a instante.

Una fuente v = 20 sen πt V alimenta un resistor de 5 kΩ (la conexión de la figura 2.8). La corriente es
i = v/R = 4 sen πt mA y la potencia p = v·i = 80 sen² πt mW, que nunca es negativa. Se calcula sobre un período
(2 s): el valor pico de i, el máximo de p y su promedio.

Respuesta del libro: i = 4 sen πt mA y p = 80 sen² πt mW (pico de 4 mA, máximo de 80 mW, promedio de 40 mW).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R = 5e3  # Ω
    t = np.linspace(0.0, 2.0, 200001)  # un período de sen πt, con pasos de 10 µs
    v = 20 * np.sin(np.pi * t)
    i = v / R
    p = v * i
    p_media = np.trapezoid(p, t) / 2.0  # integral sobre el período dividida por el período
    return {'i pico [mA]': i.max() * 1e3, 'p máx [mW]': p.max() * 1e3, 'p media [mW]': p_media * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
