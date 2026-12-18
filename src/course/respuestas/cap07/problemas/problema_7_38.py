"""Problema 7.38 (Alexander y Sadiku, 3.ª ed., sección 7.4): respuesta de escalón a partir de la ecuación.

di/dt + 3i = 2u(t) con i(0) = 0: τ = 1/3 s e i(∞) = 2/3 A; i(t) = i(∞)(1 − e^(−t/τ)).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 1.0 / 3.0
    i_inf = 2.0 / 3.0
    return {
        'τ [s]': tau,
        'i(0+) [A]': 0.0,
        'i(∞) [A]': i_inf,
        'i(t) [A]': f'${i_inf:.4g} - {i_inf:.4g}e^{{-{1 / tau:.4g}t}}$',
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
