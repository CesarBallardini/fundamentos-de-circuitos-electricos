"""Problema 7.66 (Alexander y Sadiku, 3.ª ed., sección 7.7): integrador con pérdidas.

Amplificador inversor con 20 kΩ de entrada y 50 kΩ ∥ 0.5 µF de realimentación; vs pasa de 0 a 1 V en t = 0 y el
capacitor parte descargado. La entrada inversora es tierra virtual: la corriente vs/20 kΩ carga el paralelo RC,
vo tiende a −(50/20)·1 V con τ = 50 kΩ·0.5 µF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo_inf = -50e3 / 20e3 * 1.0
    tau = 50e3 * 0.5e-6
    return {
        'τ [s]': tau,
        'vo(0+) [V]': 0.0,
        'vo(∞) [V]': vo_inf,
        'vo(t) [V]': f'${vo_inf:.4g} + {-vo_inf:.4g}e^{{-{1 / tau:.4g}t}}$',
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
