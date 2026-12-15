"""Ejemplo 7.11 (Alexander y Sadiku, 3.ª ed., sección 7.5, pp. 278–279): dos fuentes y una corriente que salta.

Figura 7.45: la fuente 30u(t) V con 10 Ω (corriente i hacia el nodo) alimenta el nodo del capacitor de 1/4 F
(tensión v) y de 20 Ω; hasta t = 0 un interruptor une además ese nodo con una fuente de 10 V, y en t = 0 se abre.
Antes, 30u(t) = 0: v = 10 V e i = (0 − 10)/10 A. Después, v(∞) sale del divisor 10 Ω–20 Ω de 30 V, τ = (10 ∥ 20)·C,
i(0+) = (30 − 10)/10 A con el capacitor todavía en 10 V e i(∞) = 30/30 A.

Respuesta del libro: v = 10 V e i = −1 A para t < 0; v = 20 − 10e^(−0.6t) V e i = 1 + e^(−0.6t) A para t > 0.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 0.25  # F
    v_antes = 10.0  # la fuente de 10 V fija la tensión del capacitor
    i_antes = (0.0 - v_antes) / 10.0  # 30u(t) = 0 antes de t = 0
    v_inf = 30.0 * 20.0 / (10.0 + 20.0)
    tau = par(10.0, 20.0) * C
    i0 = (30.0 - v_antes) / 10.0  # en 0+ el capacitor sigue en 10 V
    i_inf = 30.0 / (10.0 + 20.0)
    k = 1.0 / tau
    return {
        'v, t < 0 [V]': v_antes,
        'i, t < 0 [A]': i_antes,
        'τ [s]': tau,
        'v(t), t > 0 [V]': f'${v_inf:.4g} - {v_inf - v_antes:.4g}e^{{-{k:.4g}t}}$',
        'i(t), t > 0 [A]': f'${i_inf:.4g} + {i0 - i_inf:.4g}e^{{-{k:.4g}t}}$'.replace('+ 1e', '+ e'),
        'i(0+) [A]': i0,
        'v(∞) [V]': v_inf,
        'i(∞) [A]': i_inf,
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
