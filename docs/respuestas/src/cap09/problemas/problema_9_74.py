"""Problema 9.74 (Alexander y Sadiku, 3.ª ed., sección 9.8): un desfasador RL de 90°.

Diseño (hay otras respuestas válidas): dos etapas iguales, R en serie y L en derivación, con la salida en la
segunda L y R = ωL a ω = 1000 rad/s: R = 10 Ω y L = 10 mH. Vo/Vi = −X²/(R² − X² + j3RX) = j/3, un adelanto de 90°.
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
    omega, R, L = 1e3, 10.0, 10e-3
    ZL = 1j * omega * L
    return {'ω [rad/s]': omega, 'R [Ω]': R, 'L [mH]': L * 1e3, 'Vo/Vi': escalera([R, R], [ZL, ZL])}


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
