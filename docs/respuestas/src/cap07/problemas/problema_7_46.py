"""Problema 7.46 (Alexander y Sadiku, 3.ª ed., sección 7.5): carga de un capacitor desde una fuente de corriente.

La fuente is = 5u(t) A, en paralelo con 6 Ω, alimenta por 2 Ω el capacitor de 0.25 F. Por transformación de
fuente es 30 V con 6 Ω: v(∞) = 30 V, τ = (6 + 2)·0.25 s, y v(0) = 0 porque is = 0 antes.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_inf = 5.0 * 6.0
    tau = (6.0 + 2.0) * 0.25
    return {
        'τ [s]': tau,
        'v(0+) [V]': 0.0,
        'v(∞) [V]': v_inf,
        'v(t) [V]': f'${v_inf:.4g} - {v_inf:.4g}e^{{-t/{tau:.4g}}}$',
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
