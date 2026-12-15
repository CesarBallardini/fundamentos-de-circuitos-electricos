"""Problema 7.62 (Alexander y Sadiku, 3.ª ed., sección 7.6): un inductor alimentado desde los dos lados.

Una fuente u(t − 1) V con 3 Ω y otra u(t) V con 6 Ω alimentan, desde los dos lados, el nodo del inductor de 2 H
(i, i(0) = 0). Con las fuentes apagadas el inductor ve 3 ∥ 6 Ω, τ = 1 s. Por superposición, la fuente u(t) aporta
1/6 A en régimen desde t = 0 y la u(t − 1), 1/3 A desde t = 1.
"""

import math
import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 2.0 / par(3.0, 6.0)
    i_inf1 = 1.0 / 6.0
    i1 = i_inf1 * (1.0 - math.exp(-1.0 / tau))
    i_inf2 = 1.0 / 6.0 + 1.0 / 3.0
    return {
        'τ [s]': tau,
        'i(t), 0 < t < 1 [A]': f'${i_inf1:.4g} - {i_inf1:.4g}e^{{-t}}$',  # τ = 1 s
        'i(1) [A]': i1,
        'i(t), t > 1 [A]': f'${i_inf2:.4g} - {i_inf2 - i1:.4g}e^{{-(t-1)}}$',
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
