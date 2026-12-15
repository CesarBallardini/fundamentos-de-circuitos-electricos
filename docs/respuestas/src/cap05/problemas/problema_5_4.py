"""Problema 5.4 (Alexander y Sadiku, 3.ª ed., sección 5.2): la entrada inversora que da una salida dada.

Amplificador de ganancia A = 2×10⁶ con 1 mV en la entrada no inversora (v2) y salida vo = −4 V. De
vo = A(v2 − v1) se despeja la entrada inversora: v1 = v2 − vo/A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    A, v2, vo = 2e6, 1e-3, -4.0
    return {'v1 [mV]': (v2 - vo / A) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
