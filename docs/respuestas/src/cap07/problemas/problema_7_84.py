"""Problema 7.84 (Alexander y Sadiku, 3.ª ed., sección 7.9): tiempo para que la corriente de una bobina llegue al 60 %.

Bobina de 160 mH y 8 Ω a la que se aplica una tensión constante: i = I(1 − e^(−t/τ)) con τ = L/R, y
i = 0.6I da t = τ·ln 2.5. El tiempo no depende de la tensión aplicada.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 160e-3 / 8.0
    return {'τ [ms]': tau * 1e3, 't 60 % [ms]': tau * math.log(1.0 / (1.0 - 0.6)) * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
