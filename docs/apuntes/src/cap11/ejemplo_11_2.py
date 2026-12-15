"""Ejemplo 11.2 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 461): potencia promedio en una impedancia.

La tensión V = 120∠0° V (fasor de pico) se aplica a Z = 30 − j70 Ω. La corriente es I = V/Z y la potencia
promedio, P = ½|V||I| cos(θv − θi), que es también ½|I|²R con la parte resistiva de Z.

Respuesta del libro: I = 1.576∠66.8° A, P = 37.24 W.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = 120.0  # V, pico, ángulo 0°
    Z = 30 - 70j  # Ω
    I_carga = V / Z
    P = 0.5 * (V * I_carga.conjugate()).real  # igual a 0.5 * abs(I_carga)**2 * Z.real
    return {'|I| [A]': abs(I_carga), '∠I [°]': math.degrees(cmath.phase(I_carga)), 'P [W]': P}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
