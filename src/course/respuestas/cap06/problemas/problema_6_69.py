"""Problema 6.69 (Alexander y Sadiku, 3.ª ed., sección 6.6): integrador con entrada escalonada.

Integrador con R = 4 MΩ y C = 1 µF (RC = 4 s) y la entrada de la figura 6.88: escalones de 20, 10, −20, −20, −10
y 20 mV de 1 ms cada uno (el tercero dura 2 ms); 0 después. Con entrada constante en cada tramo la salida es una
recta de pendiente −vi/RC: se calcula su valor en cada quiebre.
"""

import sys

import numpy as np


def numero(x):
    """Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico."""
    return f'{x:.4g}'.replace('-', '−')


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RC = 4.0  # s, 4 MΩ·1 µF
    t = [0.0, 1e-3, 2e-3, 4e-3, 5e-3, 6e-3]  # s
    vi = [20e-3, 10e-3, -20e-3, -10e-3, 20e-3]  # V en cada tramo

    def vo(x):
        """Salida en el instante x, sumando tramo por tramo −(1/RC)·vi·(tiempo transcurrido en el tramo)."""
        total = 0.0
        for t0, t1, v in zip(t[:-1], t[1:], vi, strict=True):
            total += -1 / RC * v * float(np.clip(x - t0, 0.0, t1 - t0))
        return total

    puntos = '; '.join(f'{numero(round(vo(x) * 1e6, 9) + 0.0)} en {numero(x * 1e3)} ms' for x in t)
    return {'vo(t) [µV]': f'rectas que unen {puntos}; 0 después'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
