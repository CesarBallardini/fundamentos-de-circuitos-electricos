"""Problema 17.75 (Alexander y Sadiku, 3.ª ed., sección 17.8): capacitor de un pasabajas RC para un tren de pulsos.

Tren de pulsos de 1 V, T = 10 ms y τ = 1 ms, en un RC con R = 2 kΩ; se pide que la cd de la salida sea 50
veces la fundamental. Tabla 17.3 (fila 2): cd = Aτ/T y A1 = (2A/π)sen(πτ/T). El RC no altera la cd y divide la
fundamental por sqrt(1 + (ω0RC)²), así que Aτ/T = 50·A1/sqrt(1 + (ω0RC)²), con ω0 = 2π/T. Es el valor mínimo:
cualquier C mayor da una relación mayor que 50.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    A, T, tau, R = 1.0, 10e-3, 1e-3, 2e3
    cd = A * tau / T
    a1 = 2 * A / math.pi * math.sin(math.pi * tau / T)
    x = math.sqrt((50 * a1 / cd) ** 2 - 1)  # ω0RC
    C = x / (2 * math.pi / T * R)
    return {'cd [V]': cd, 'A1 entrada [V]': a1, 'C [µF]': C * 1e6}


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
