"""Ejemplo 14.7 (Alexander y Sadiku, 3.ª ed., sección 14.5, pp. 633–634): un circuito resonante en serie de alta Q.

Figura 14.24: la fuente 20 sen ωt V alimenta R = 2 Ω, L = 1 mH y C = 0.4 µF en serie. ω0 = 1/√(LC); las
frecuencias de media potencia, ω1,2 = ∓R/2L + √((R/2L)² + 1/LC); B = R/L y Q = ω0L/R. En ω0 la impedancia es R y
la corriente vale Vm/R; en ω1 y ω2, |Z| = √2·R y la corriente es Vm/(√2·R).

Respuesta del libro: ω0 = 50 krad/s, ω1 = 49 krad/s, ω2 = 51 krad/s, B = 2 krad/s, Q = 25; la corriente es
10 A en ω0 y 7.071 A en ω1 y ω2 (el libro redondea ω1 y ω2: valen 49.01 y 51.01 krad/s).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, L, C, Vm = 2.0, 1e-3, 0.4e-6, 20.0
    omega0 = 1 / math.sqrt(L * C)
    raiz = math.sqrt((R / (2 * L)) ** 2 + 1 / (L * C))
    return {
        'ω0 [krad/s]': omega0 / 1e3,
        'ω1 [krad/s]': (raiz - R / (2 * L)) / 1e3,
        'ω2 [krad/s]': (raiz + R / (2 * L)) / 1e3,
        'B [krad/s]': R / L / 1e3,
        'Q': omega0 * L / R,
        'I en ω0 [A]': Vm / R,
        'I en ω1 y ω2 [A]': Vm / (math.sqrt(2) * R),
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
