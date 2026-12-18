"""Problema 6.12 (Alexander y Sadiku, 3.ª ed., sección 6.2): potencia de un capacitor en paralelo con un resistor.

Capacitor de 100 mF en paralelo con 12 Ω, con la tensión v = 6e^(−2000t) V. La corriente que entra al par es
i = C dv/dt + v/R = (C·(−2000) + 1/R)·6e^(−2000t), y p = v·i = 36(C·(−2000) + 1/R)e^(−4000t).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    C, R = 100e-3, 12.0  # F, Ω
    coeficiente = 36 * (C * -2000 + 1 / R)  # W
    return {'p(t) [W]': f'${coeficiente:.4g}e^{{-4000t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
