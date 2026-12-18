"""Problema 18.40 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC serie con un triángulo.

Triángulo de 1 V de pico en t = 1 s y 2 s de base, aplicado a un RC serie de 2 Ω y 1 F; i es la de la malla.

Planteo: V = (1 − e^(−jω))²/(jω)²; I = jωV/(1 + j2ω) = (1 − e^(−jω))²[1/jω − 1/(jω + ½)], y 1/jω − 1/(jω + ½) ⇔
g(t); cada e^(−jωk) retarda k segundos. Nota: Por tramos: 1 − e^(−t/2) entre 0 y 1; −1 − e^(−t/2) + 2e^(−(t − 1)/2)
entre 1 y 2; −(√e − 1)² e^(−t/2) después. El enunciado dice «atención» por tensión de la fuente.

La expresión de i(t) va como texto; el programa evalúa i en t = 1 s con la misma fórmula.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    texto = '$g(t) - 2g(t - 1) + g(t - 2)$, con $g(t) = (1 - e^{-t/2})u(t)$'

    def g(t):
        """La inversa de 1/jω − 1/(jω + ½): (1 − e^(−t/2))u(t), en A."""
        return 1 - math.exp(-t / 2) if t > 0 else 0.0

    def i(t):
        """Corriente de la malla: (1 − e^(−jω))² desarrollado da g(t) − 2g(t − 1) + g(t − 2)."""
        return g(t) - 2 * g(t - 1) + g(t - 2)

    return {'i(t) [A]': texto, 'i(1 s) [A]': i(1.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
