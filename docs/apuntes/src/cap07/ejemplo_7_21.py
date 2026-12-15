"""Ejemplo 7.21 (Alexander y Sadiku, 3.ª ed., sección 7.9, pp. 297–298): tiempo de retardo de un relevador.

Figura 7.77: la bobina del relevador, de 150 Ω y 30 mH, se conecta a 12 V; su corriente crece desde cero hacia
12/150 A con τ = L/R, y el relevador actúa al llegar a 50 mA: 50 = 80(1 − e^(−td/τ)), td = τ·ln(80/30).

Respuesta del libro: td = 0.1962 ms (i(∞) = 80 mA, τ = 0.2 ms).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, Vs, i_d = 150.0, 30e-3, 12.0, 50e-3  # Ω, H, V, A
    i_inf = Vs / R
    tau = L / R
    t_d = tau * math.log(i_inf / (i_inf - i_d))
    return {'i(∞) [mA]': i_inf * 1e3, 'τ [ms]': tau * 1e3, 'td [ms]': t_d * 1e3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
