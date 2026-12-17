"""Problema 18.44 (Alexander y Sadiku, 3.ª ed., sección 18.4): pulso de 10 V sobre un RL, con Thévenin.

Pulso de 10 V entre 0 y 2 s; 2 Ω en serie hacia 2 Ω en paralelo con 1 H; vo es la del inductor.

Planteo: Thévenin: Vth = Vs/2, Rth = 1 Ω; Vo = Vth·jω/(1 + jω) con Vs = 10(1 − e^(−j2ω))/jω, así que Vo = 5(1 −
e^(−j2ω))/(1 + jω).

El programa plantea el Thévenin visto desde el inductor y evalúa vo en t = 1 s; la expresión de vo(t) va como texto.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R1, R2, L = 2.0, 2.0, 1.0  # Ω, Ω, H
    V = 10.0  # V, altura del pulso (0 < t < 2 s)
    Vth = V * R2 / (R1 + R2)  # Thévenin visto desde el inductor
    Rth = R1 * R2 / (R1 + R2)
    tau = L / Rth  # s

    def vo(t):
        """Tensión del inductor: cada flanco del pulso da Vth·e^(−t/τ), con signo, desde su instante."""
        return sum(signo * Vth * math.exp(-(t - t0) / tau) for signo, t0 in ((1, 0.0), (-1, 2.0)) if t >= t0)

    return {'vo(1 s) [V]': vo(1.0), 'vo(t) [V]': '$5e^{-t}u(t) - 5e^{-(t - 2)}u(t - 2)$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
