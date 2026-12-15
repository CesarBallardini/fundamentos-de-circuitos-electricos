"""Problema 7.72 (Alexander y Sadiku, 3.ª ed., sección 7.7): seguidor que carga un capacitor con valor inicial.

Un seguidor de tensión recibe 3u(t) V; su salida alimenta C = 10 µF (v, v(0) = −2 V) en serie con R = 10 kΩ (io)
a tierra. La salida del seguidor es 3 V: el capacitor va de −2 V a 3 V con τ = RC, e io = (3 − v)/R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C, v0, v_inf = 10e3, 10e-6, -2.0, 3.0
    tau = R * C
    io0 = (3.0 - v0) / R
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'io(0+) [mA]': io0 * 1e3,
        'io(∞) [mA]': 0.0,
        'io(t) [mA]': f'${io0 * 1e3:.4g}e^{{-{k:.4g}t}}$',
        'v(t) [V]': f'${v_inf:.4g} - {v_inf - v0:.4g}e^{{-{k:.4g}t}}$',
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
