"""Problema 6.35 (Alexander y Sadiku, 3.ª ed., sección 6.4): inductancia a partir de una rampa de corriente.

La corriente de un inductor pasa linealmente de 50 mA a 100 mA en 2 ms, con 160 mV entre sus terminales. Con
di/dt constante, L = v/(di/dt) = v·Δt/Δi.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'L [mH]': 0.160 * 2e-3 / (0.100 - 0.050) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
