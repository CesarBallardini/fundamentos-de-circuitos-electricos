"""Problema 9.75 (Alexander y Sadiku, 3.ª ed., sección 9.8): un circuito que pasa de seno a coseno.

Diseño (hay otras respuestas válidas): cos ωt = sen(ωt + 90°), así que hace falta adelantar 90°. Dos etapas
C serie y R en derivación con 1/(ωC) = R a ω = 1000 rad/s (R = 1 kΩ, C = 1 µF) dan Vo/Vi = j/3; con
vi = sen ωt (fasor 1∠−90°), Vo = (j/3)(1∠−90°) = 1/3: vo = (1/3) cos 1000t.
"""

import cmath
import math
import sys


def escalera(series, derivaciones):
    """Vo/Vi de una escalera: series[k] seguida de derivaciones[k] a tierra; la salida es la última derivación.

    Se recorre desde la salida, con Vo = 1 y sin carga, hacia la entrada: cada derivación suma corriente y cada
    impedancia serie suma tensión; Vo/Vi es la inversa de la tensión que queda en la entrada.
    """
    v, i = 1.0 + 0j, 0j
    for z_serie, z_derivacion in zip(reversed(series), reversed(derivaciones), strict=True):
        i = i + v / z_derivacion
        v = v + i * z_serie
    return 1 / v


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    omega, R, C = 1e3, 1e3, 1e-6
    Zc = 1 / (1j * omega * C)
    H = escalera([Zc, Zc], [R, R])
    return {
        'ω [rad/s]': omega,
        'R [kΩ]': R / 1e3,
        'C [µF]': C * 1e6,
        'Vo/Vi': H,
        'vo(t) con vi = sen ωt': r'$\tfrac{1}{3}\cos(1000t)$',  # H·(1∠−90°) = 1/3∠0°
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
