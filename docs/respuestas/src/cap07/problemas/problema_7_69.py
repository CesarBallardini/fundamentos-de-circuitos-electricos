"""Problema 7.69 (Alexander y Sadiku, 3.ª ed., sección 7.7): inversor con realimentación RC al conectar 4 V.

4 V, 10 kΩ y una llave que se cierra en t = 0 llegan a la entrada inversora; la realimentación es 20 kΩ + 100 kΩ
en serie, en paralelo con 25 mF; la entrada no inversora está a tierra y el capacitor parte descargado. Por la
tierra virtual entran 4 V/10 kΩ al paralelo RC: vo(∞) = −(120/10)·4 V y τ = 120 kΩ·25 mF (con los 25 mF
impresos, 3000 s).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Rf, C = 20e3 + 100e3, 25e-3
    vo_inf = -Rf / 10e3 * 4.0
    tau = Rf * C
    return {
        'τ [s]': tau,
        'vo(0+) [V]': 0.0,
        'vo(∞) [V]': vo_inf,
        'vo(t) [V]': f'${vo_inf:.4g} + {-vo_inf:.4g}e^{{-t/{tau:.4g}}}$',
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
