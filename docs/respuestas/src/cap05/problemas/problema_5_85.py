"""Problema 5.85 (Alexander y Sadiku, 3.ª ed., sección 5.10): la realimentación que da 10 mW en la carga.

Figura 5.104: no inversor con vs = 2 V, 40 kΩ de la entrada inversora a tierra y R de realimentación; la
carga de 10 kΩ debe disipar 10 mW. vo²/10k = 10 mW da vo = 10 V, y 1 + R/40k = vo/vs = 5.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vo = math.sqrt(10e-3 * 1e4)  # vo²/10k = 10 mW
    return {'R [kΩ]': ((vo / 2.0 - 1) * 4e4) * 1e-3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
