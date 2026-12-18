"""Problema 7.71 (Alexander y Sadiku, 3.ª ed., sección 7.7): un no inversor que carga un capacitor.

vs = 3 V en la entrada no inversora de un amplificador de ganancia 1 + 10k/10k; la salida carga, por 20 kΩ, el
capacitor de 10 µF (v), descargado. La salida es una fuente ideal de 6 V: carga RC con τ = 20 kΩ·10 µF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_inf = 3.0 * (1.0 + 10e3 / 10e3)
    tau = 20e3 * 10e-6
    return {
        'τ [s]': tau,
        'v(0+) [V]': 0.0,
        'v(∞) [V]': v_inf,
        'v(t) [V]': f'${v_inf:.4g} - {v_inf:.4g}e^{{-{1 / tau:.4g}t}}$',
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
