"""Problema 5.39 (Alexander y Sadiku, 3.ª ed., sección 5.6): la entrada que da una salida dada.

Figura 5.76: sumador inversor con 50 kΩ de realimentación; entran +2 V por 10 kΩ, v2 por 20 kΩ y −1 V por
50 kΩ, y la salida vale −16.5 V. La LCK en la tierra virtual establece que las corrientes de entrada suman −vo/Rf:
2/10k + v2/20k − 1/50k = 16.5/50k, de donde se obtiene v2.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Rf, vo = 50e3, -16.5
    return {'v2 [V]': (-vo / Rf - 2.0 / 10e3 - (-1.0) / 50e3) * 20e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
