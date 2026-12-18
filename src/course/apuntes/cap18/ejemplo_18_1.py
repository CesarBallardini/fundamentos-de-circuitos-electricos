"""Ejemplo 18.1 (Alexander y Sadiku, 3.ª ed., sección 18.2, pp. 813–814): pares del impulso, de e^(jω0t) y del coseno.

a) Por la propiedad de selección, ∫ δ(t − t0)e^(−jωt) dt = e^(−jωt0); con t0 = 0, F[δ(t)] = 1.
b) La inversa de δ(ω − ω0) es e^(jω0t)/2π, así que F[e^(jω0t)] = 2πδ(ω − ω0) y, con ω0 = 0, F[1] = 2πδ(ω).
c) cos ω0t = (e^(jω0t) + e^(−jω0t))/2 da dos impulsos de peso π, en ±ω0.

Las respuestas son expresiones con impulsos y el programa las escribe como texto. Para mostrar el origen del
impulso de b) se calcula, con quad, el área de la transformada de e^(jω0t)e^(−ε|t|), que es el pico
2ε/(ε² + (ω − ω0)²): vale 2π para todo ε, y al reducir ε el pico se estrecha hasta ser 2πδ(ω − ω0)
(ω0 = 3 rad/s y ε = 0.1, datos supuestos de la comprobación).

Respuesta del libro: a) e^(−jωt0) y 1; b) 2πδ(ω − ω0) y 2πδ(ω); c) πδ(ω − ω0) + πδ(ω + ω0).
"""

import sys

import numpy as np
from scipy.integrate import quad


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    w0, eps = 3.0, 0.1  # rad/s; datos supuestos de la comprobación

    def pico(w):
        """Transformada de e^(jω0t)e^(−ε|t|): un pico de ancho ε centrado en ω0."""
        return 2 * eps / (eps**2 + (w - w0) ** 2)

    area = quad(pico, -np.inf, w0, epsabs=1e-12, epsrel=1e-10)[0]
    area += quad(pico, w0, np.inf, epsabs=1e-12, epsrel=1e-10)[0]
    return {
        'a) transformada de δ(t − t0)': 'e^(−jωt0)',
        'a) transformada de δ(t)': '1',
        'b) transformada de e^(jω0t)': '2π δ(ω − ω0)',
        'b) transformada de 1': '2π δ(ω)',
        'c) transformada de cos ω0t': 'π δ(ω − ω0) + π δ(ω + ω0)',
        'b) área del pico con ε = 0.1': area,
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
