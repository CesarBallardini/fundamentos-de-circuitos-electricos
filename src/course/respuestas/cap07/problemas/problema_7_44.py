"""Problema 7.44 (Alexander y Sadiku, 3.ª ed., sección 7.5): corriente del capacitor al cambiar de fuente.

Una llave de dos vías pasa, en t = 0, de una fuente de 30 V a una de 12 V; 6 Ω llevan al nodo n, con 3 Ω y 2 F
(corriente i) a tierra. La tensión del capacitor va del divisor 3/9 de 30 V al de 12 V, con τ = (6 ∥ 3)·2 F; su
corriente es i = C dv/dt, que en 0+ vale C[v(∞) − v(0)]/τ y decae a cero.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C = 2.0  # F
    v0 = 30.0 * 3.0 / (6.0 + 3.0)
    v_inf = 12.0 * 3.0 / (6.0 + 3.0)
    tau = par(6.0, 3.0) * C
    i0 = C * (v_inf - v0) / tau
    return {
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': 0.0,
        'i(t) [A]': f'${i0:.4g}e^{{-t/{tau:.4g}}}$',
        'v(t) [V]': f'${v_inf:.4g} + {v0 - v_inf:.4g}e^{{-t/{tau:.4g}}}$',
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
