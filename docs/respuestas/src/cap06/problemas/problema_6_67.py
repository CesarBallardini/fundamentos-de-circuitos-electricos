"""Problema 6.67 (Alexander y Sadiku, 3.ª ed., sección 6.6): salida de un integrador con entrada senoidal.

Integrador inversor con R = 50 kΩ y C = 0.04 µF; entrada 10 sen 50t mV. vo = −(1/RC)∫₀ᵗ vi dτ, con 1/RC = 500 s⁻¹:
vo = −500·(10/50)(1 − cos 50t) mV. Si el capacitor comienza con vo(0) = 100 mV, queda sólo la parte alterna.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    RC = 50e3 * 0.04e-6  # s
    a = 1 / RC * 10 / 50  # mV
    return {'vo(t) [mV]': f'$-{a:g}(1-\\cos 50t)$', 'vo(t) con vo(0) = 100 mV [mV]': f'${a:g}\\cos 50t$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
