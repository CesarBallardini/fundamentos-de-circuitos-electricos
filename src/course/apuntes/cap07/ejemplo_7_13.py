"""Ejemplo 7.13 (Alexander y Sadiku, 3.ª ed., sección 7.6, pp. 283–284): dos maniobras sucesivas.

Figura 7.53: en t = 0 se cierra S1, que conecta 40 V y 4 Ω al nodo P; de P salen 6 Ω en serie con 5 H (i). En
t = 4 s se cierra S2, que une P con una fuente de 10 V por 2 Ω. Entre 0 y 4 s: i(∞) = 40/10 A, τ1 = 5/10 s,
i = 4(1 − e^(−2t)). Después de 4 s: LCK en P con el inductor en cortocircuito, (40 − vP)/4 + (10 − vP)/2 = vP/6,
i(∞) = vP/6, τ2 = 5/(6 + 4 ∥ 2) s, desde i(4).

Respuesta del libro: i = 4(1 − e^(−2t)) A entre 0 y 4 s, i = 2.727 + 1.273e^(−1.4667(t − 4)) A después; i(2) = 3.93
A e i(5) = 3.02 A (redondea i(4) a 4 A: con i(4) = 3.9987 A el coeficiente es 1.271).
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 5.0  # H
    i_inf1, tau1 = 40.0 / (4.0 + 6.0), L / (4.0 + 6.0)

    def i1(t):
        return i_inf1 * (1.0 - math.exp(-t / tau1))

    i4 = i1(4.0)
    vP = (40.0 / 4.0 + 10.0 / 2.0) / (1.0 / 4.0 + 1.0 / 2.0 + 1.0 / 6.0)  # LCK en P, inductor en cortocircuito
    i_inf2, tau2 = vP / 6.0, L / (6.0 + par(4.0, 2.0))

    def i2(t):
        return i_inf2 + (i4 - i_inf2) * math.exp(-(t - 4.0) / tau2)

    return {
        'τ1 [s]': tau1,
        'i(t), 0 < t < 4 [A]': f'${i_inf1:.4g} - {i_inf1:.4g}e^{{-{1 / tau1:.4g}t}}$',
        'i(4) [A]': i4,
        'τ2 [s]': tau2,
        'i(t), t > 4 [A]': f'${i_inf2:.4g} + {i4 - i_inf2:.4g}e^{{-{1 / tau2:.4g}(t-4)}}$',
        'i(2) [A]': i1(2.0),
        'i(5) [A]': i2(5.0),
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
