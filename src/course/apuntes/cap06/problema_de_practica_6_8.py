"""Problema de práctica 6.8 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 229): tensión y energía de un inductor.

Por un inductor de 1 mH circula i = 20 cos 100t mA. De (6.18), v = L di/dt = −L·ω·Im·sen ωt; de (6.24),
w = L·i²/2 = L·Im²·cos² ωt/2.

Respuesta del libro: −2 sen 100t mV, 0.2 cos² 100t µJ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 1e-3  # H
    Im, omega = 20e-3, 100.0  # A, rad/s
    Vm = L * omega * Im  # V, amplitud de la tensión
    Wm = 0.5 * L * Im**2  # J, energía máxima
    return {
        'v(t) [mV]': f'$-{Vm * 1e3:g}\\sin 100t$',
        'w(t) [µJ]': f'${Wm * 1e6:g}\\cos^2 100t$',
        'v mín [mV]': -Vm * 1e3,
        'w máx [µJ]': Wm * 1e6,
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
