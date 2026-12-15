"""Ejemplo 18.7 (Alexander y Sadiku, 3.ª ed., sección 18.4, p. 830): un RC con entrada exponencial.

Figura 18.18: vi(t) = 2e^(−3t)u(t) V, un resistor de 2 Ω en serie y un capacitor de 1 F; vo es la tensión del
capacitor (+ arriba). Vi(ω) = 2/(3 + jω) y, por el divisor de tensión, H(ω) = 1/(1 + j2ω), así que
Vo(ω) = 1/((3 + jω)(0.5 + jω)). Con s = jω, los residuos en −0.5 y −3 dan vo(t) = 0.4(e^(−0.5t) − e^(−3t))u(t).
El máximo está donde la derivada se anula, 0.5e^(−0.5t) = 3e^(−3t), en t = ln 6/2.5.

Respuesta del libro: vo(t) = 0.4(e^(−0.5t) − e^(−3t))u(t) V.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    p1, p2 = -0.5, -3.0  # polos de Vo(s) = 1/((s + 3)(s + 0.5))
    k1 = 1 / (p1 - p2)  # residuo en −0.5
    k2 = 1 / (p2 - p1)  # residuo en −3

    def vo(t):
        """La tensión del capacitor, en V, para t ≥ 0."""
        return k1 * math.exp(p1 * t) + k2 * math.exp(p2 * t)

    t_max = math.log(p2 / p1) / (p1 - p2)  # donde vo' = 0
    return {
        'residuo en s = −0.5': k1,
        'residuo en s = −3': k2,
        'vo(t) [V]': f'{k1:.6g}(e^(−0.5t) − e^(−3t)) u(t)',
        'vo(1 s) [V]': vo(1.0),
        't del máximo [s]': t_max,
        'vo máx [V]': vo(t_max),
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
