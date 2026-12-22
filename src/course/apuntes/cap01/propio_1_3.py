"""Ejemplo propio 1.3 (apuntes del capítulo 1, sección 1.5): un resistor en la red de 50 Hz.

Un calefactor conectado a la red tiene v = 300 cos 100πt V y por su terminal + entra i = 4 cos 100πt A. La potencia
absorbida p = v·i se integra en un período (20 ms, con scipy.integrate.quad); la potencia media es esa energía
dividida por el período, y la energía de 3 h de uso es la potencia media por el tiempo.

Resultado de los apuntes: wT = 12 J, P media = 600 W, p máxima = 1200 W, 1.8 kWh en 3 h.
"""

import math
import sys

from scipy.integrate import quad


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    periodo = 1 / 50  # s

    def potencia(t):
        return 300 * math.cos(100 * math.pi * t) * 4 * math.cos(100 * math.pi * t)  # W

    w_t, _ = quad(potencia, 0.0, periodo)
    p_media = w_t / periodo
    return {
        'wT [J]': w_t,
        'P media [W]': p_media,
        'p max [W]': potencia(0.0),
        'w en 3 h [kWh]': p_media * 3 / 1000,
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
