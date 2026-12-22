"""Problema de práctica 7.16 (Alexander y Sadiku, 3.ª ed., sección 7.7, p. 289): capacitor tras un no inversor.

Figura 7.62: vi = 2u(t) V en la entrada no inversora; R1 = 20 kΩ de la entrada inversora a tierra y Rf = 40 kΩ de esa
entrada a la salida; de la salida, R2 = 10 kΩ a tierra y R3 = 10 kΩ hasta el capacitor C = 2 µF, cuya tensión es vo.

Planteo: la salida del amplificador ideal vale (1 + Rf/R1) vi sea cual sea su carga, de modo que R2 no interviene y el
capacitor se carga por R3 desde una fuente ideal: τ = R3 C.

Respuesta del libro: vo = 6(1 − e^(−50t))u(t) V.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vi, R1, Rf, R3, C = 2.0, 20e3, 40e3, 10e3, 2e-6
    vo_inf = (1.0 + Rf / R1) * vi
    tau = R3 * C
    return {
        'vo(∞) [V]': vo_inf,
        'τ [ms]': tau * 1e3,
        'vo(20 ms) [V]': vo_inf * (1.0 - math.exp(-20e-3 / tau)),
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
