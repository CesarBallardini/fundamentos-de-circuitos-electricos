"""Problema de práctica 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.6, p. 284): dos interruptores.

Figura 7.54: la fuente de 6 A con 15 Ω en paralelo; S1 se cierra en t = 0 y los conecta a la serie de 10 Ω, 20 Ω y
el inductor de 5 H (i hacia abajo); S2, en paralelo con el resistor de 20 Ω, se cierra en t = 2 s.

Planteo: la fuente con su resistor es un equivalente de Norton de 6 A y 15 Ω; entre 0 y 2 s el inductor ve
15 + 10 + 20 Ω, y desde 2 s, 15 + 10 Ω; en cada tramo, la fórmula de los tres datos desde el valor anterior.

Respuesta del libro: i = 2(1 − e^(−9t)) A entre 0 y 2 s, i = 3.6 − 1.6e^(−5(t − 2)) A después; i(1) = 1.9997 A,
i(3) = 3.589 A.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, I_N, R_N = 5.0, 6.0, 15.0
    i_inf1 = I_N * R_N / (R_N + 30.0)
    tau1 = L / (R_N + 30.0)

    def i1(t):
        return i_inf1 * (1.0 - math.exp(-t / tau1))

    i2s = i1(2.0)
    i_inf2 = I_N * R_N / (R_N + 10.0)
    tau2 = L / (R_N + 10.0)

    def i2(t):
        return i_inf2 + (i2s - i_inf2) * math.exp(-(t - 2.0) / tau2)

    return {
        'τ1 [s]': tau1,
        'i(1 s) [A]': i1(1.0),
        'i(2 s) [A]': i2s,
        'τ2 [s]': tau2,
        'i(∞) [A]': i_inf2,
        'i(3 s) [A]': i2(3.0),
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
