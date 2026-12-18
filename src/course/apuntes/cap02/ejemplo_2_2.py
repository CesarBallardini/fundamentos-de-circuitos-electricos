"""Ejemplo 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): ley de Ohm y potencia en un resistor.

Figura 2.8: una fuente de 30 V conectada a un resistor de 5 kΩ; los dos comparten el par de nodos, así que el
resistor tiene los 30 V. Se piden la corriente, la conductancia y la potencia, que resulta igual con v·i, i²R y v²G.

Respuesta del libro: i = 6 mA, G = 0.2 mS, p = 180 mW.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v = 30.0  # V
    R = 5e3  # Ω
    i = v / R
    G = 1 / R
    p = v * i  # también i**2 * R y v**2 * G
    return {'i [mA]': i * 1e3, 'G [mS]': G * 1e3, 'p [mW]': p * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
