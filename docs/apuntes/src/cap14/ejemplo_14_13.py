"""Ejemplo 14.13 (Alexander y Sadiku, 3.ª ed., sección 14.8, pp. 647–648): pasabanda activo de 250 a 3000 Hz.

Pasabanda de la figura 14.45: un pasabajas inversor (R a la entrada, R ∥ C1 en la realimentación, esquina
ω2 = 1/RC1), un pasaaltas inversor (R y C2 en serie a la entrada, R en la realimentación, esquina ω1 = 1/RC2) y
un inversor de ganancia Rf/Ri. Con R = 20 kΩ, f1 = 250 Hz y f2 = 3000 Hz se obtienen C2 y C1; la ganancia K = 10 en el
centro requiere Rf/Ri = K(f1 + f2)/f2 (ecuación 14.73), y con Ri = 10 kΩ se obtiene Rf. Las tres etapas dan
H = −(Rf/Ri)·sRC2/((1 + sRC2)(1 + sRC1)), que se evalúa en 250 y en 3000 Hz.

Respuesta del libro: C2 = 31.83 nF, C1 = 2.65 nF, Rf/Ri = 10.83 y Rf = 108.3 kΩ; |H| = 0.7071·10.829 en 250 Hz
y 0.7071·10.791 en 3000 Hz. El libro aproxima por 1 el segundo factor en 250 Hz y redondea los valores: sin
aproximar, |H| = 7.634 en las dos esquinas.
"""

import math
import sys


def h(f, r, c1, c2, ganancia):
    """H(j2πf) de las tres etapas en cascada."""
    s = 2j * math.pi * f
    return -ganancia * s * r * c2 / ((1 + s * r * c2) * (1 + s * r * c1))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, f1, f2, K, Ri = 20e3, 250.0, 3000.0, 10.0, 10e3
    C2 = 1 / (2 * math.pi * f1 * R)
    C1 = 1 / (2 * math.pi * f2 * R)
    ganancia = K * (f1 + f2) / f2  # Rf/Ri, ecuación (14.73)
    return {
        'C2 [nF]': C2 * 1e9,
        'C1 [nF]': C1 * 1e9,
        'Rf/Ri': ganancia,
        'Rf [kΩ]': ganancia * Ri / 1e3,
        '|H| en 250 Hz': abs(h(f1, R, C1, C2, ganancia)),
        '|H| en 3000 Hz': abs(h(f2, R, C1, C2, ganancia)),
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
