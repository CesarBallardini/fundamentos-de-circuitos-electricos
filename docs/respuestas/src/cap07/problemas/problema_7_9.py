"""Problema 7.9 (Alexander y Sadiku, 3.ª ed., sección 7.2): descarga de 3 mF en 4 kΩ.

6 V y 2 kΩ alimentan el paralelo de 4 kΩ y 3 mF hasta que la llave se abre en t = 0. vo(0) es el divisor
4/(2 + 4) de 6 V; después el capacitor se descarga en 4 kΩ, τ = 4 kΩ·3 mF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo0 = 6.0 * 4e3 / (2e3 + 4e3)
    tau = 4e3 * 3e-3
    return {'τ [s]': tau, 'vo(0+) [V]': vo0, 'vo(∞) [V]': 0.0, 'vo(t) [V]': f'${vo0:.4g}e^{{-t/{tau:.4g}}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
