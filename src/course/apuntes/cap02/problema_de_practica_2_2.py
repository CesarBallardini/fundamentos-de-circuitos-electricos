"""Problema de práctica 2.2 (Alexander y Sadiku, 3.ª ed., sección 2.2, p. 34): tensión, conductancia y potencia.

Figura 2.9: una fuente de corriente de 2 mA, con la flecha hacia arriba, alimenta un resistor de 10 kΩ; la corriente
i baja por el resistor y entra por el + de su tensión v. La ley de Ohm da v = i·R; G = 1/R y p = v·i.

Respuesta del libro: v = 20 V, G = 100 μS, p = 40 mW.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i, r = 2e-3, 10e3  # A, Ω
    v = i * r
    return {'v [V]': v, 'G [μS]': 1 / r * 1e6, 'p [mW]': v * i * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
