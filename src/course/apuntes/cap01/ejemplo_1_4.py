"""Ejemplo 1.4 (Alexander y Sadiku, 3.ª ed., sección 1.5, p. 12): la tensión de una lámpara.

Una fuente hace circular 2 A constantes durante 10 s por una lámpara, que convierte 2.3 kJ en luz y calor. La carga
que pasa es Δq = i·Δt y la tensión es la energía por unidad de carga, v = Δw/Δq.

Respuesta del libro: v = 115 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = 2.0  # A
    dt = 10.0  # s
    dw = 2.3e3  # J
    dq = i * dt  # C
    return {'Δq [C]': dq, 'v [V]': dw / dq}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
