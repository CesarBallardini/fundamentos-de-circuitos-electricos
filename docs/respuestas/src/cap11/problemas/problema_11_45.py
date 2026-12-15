"""Problema 11.45 (Alexander y Sadiku, 3.ª ed., sección 11.6): valores eficaces y potencia con componentes de continua.

v = 20 + 60 cos 100t V e i = 1 − 0.5 sen 100t A en la misma carga. Rms en cuadratura; la potencia es la de
continua más la de las senoides de igual frecuencia: P = V0·I0 + ½VmIm cos(θv − θi), con −0.5 sen 100t =
0.5 cos(100t + 90°): la parte alterna no aporta.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms = math.sqrt(20**2 + 60**2 / 2)
    Irms = math.sqrt(1**2 + 0.5**2 / 2)
    P = 20 * 1 + 0.5 * 60 * 0.5 * math.cos(math.radians(0 - 90))
    return {'a) Vrms [V]': Vrms, 'a) Irms [A]': Irms, 'b) P [W]': P}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
