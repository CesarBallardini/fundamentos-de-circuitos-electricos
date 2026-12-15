"""Problema 7.67 (Alexander y Sadiku, 3.ª ed., sección 7.7): seguidor de tensión con una red RC.

La salida del amplificador está unida a la entrada inversora (seguidor: vo = v); tres resistores R = 10 kΩ van
desde un nodo común a la salida, a la entrada no inversora (con C = 1 µF a tierra, v(0) = 5 V) y a tierra. En el
nodo común, (vL − v)/R + (vL − v)/R + vL/R = 0 da vL = 2v/3; en el capacitor, C dv/dt = (vL − v)/R = −v/(3R):
τ = 3RC.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C, v0 = 10e3, 1e-6, 5.0
    tau = 3.0 * R * C
    return {'τ [s]': tau, 'vo(0+) [V]': v0, 'vo(∞) [V]': 0.0, 'vo(t) [V]': f'${v0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
