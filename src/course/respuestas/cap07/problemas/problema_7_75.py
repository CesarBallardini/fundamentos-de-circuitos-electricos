"""Problema 7.75 (Alexander y Sadiku, 3.ª ed., sección 7.7): no inversor con un RC paralelo en la realimentación.

Amplificador no inversor con vs = 4u(t) V; la entrada inversora tiene 20 kΩ a tierra y 10 kΩ ∥ 2 µF (v, io)
hasta la salida, con v(0) = 1 V. La entrada inversora sigue a vs = 4 V: por el paralelo RC circula siempre la
corriente de 20 kΩ, io = −4 V/20 kΩ (hacia la entrada); v va de 1 V a io·10 kΩ con τ = 10 kΩ·2 µF, y vo = vs − v.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vs, R, C, v0 = 4.0, 10e3, 2e-6, 1.0
    io = -vs / 20e3  # corriente del paralelo RC, del nodo inversor hacia la salida
    v_inf = io * R
    tau = R * C
    vo0, vo_inf = vs - v0, vs - v_inf
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': vo_inf,
        'vo(t) [V]': f'${vo_inf:.4g} - {vo_inf - vo0:.4g}e^{{-{k:.4g}t}}$',
        'io(t), t > 0 [mA]': io * 1e3,
        'v(t) [V]': f'${v_inf:.4g} + {v0 - v_inf:.4g}e^{{-{k:.4g}t}}$',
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
