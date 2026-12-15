"""Problema 7.58 (Alexander y Sadiku, 3.ª ed., sección 7.6): el circuito del problema 7.17 con una fuente de 20 V.

La fuente v(t) = 20u(t) V, con 1 Ω en serie, llega a la salida vo, cargada por 3 Ω en serie con 1/4 H;
i(0) = 10 A. i(∞) = 20/(1 + 3) A, τ = (1/4)/4 s, y vo = v − 1 Ω·i.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0, i_inf = 10.0, 20.0 / (1.0 + 3.0)
    tau = 0.25 / (1.0 + 3.0)
    vo0, vo_inf = 20.0 - 1.0 * i0, 20.0 - 1.0 * i_inf
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': vo_inf,
        'vo(t) [V]': f'${vo_inf:.4g} - {vo_inf - vo0:.4g}e^{{-{k:.4g}t}}$',
        'i(t) [A]': f'${i_inf:.4g} + {i0 - i_inf:.4g}e^{{-{k:.4g}t}}$',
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
