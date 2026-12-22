"""Ejemplo propio 6.7 (apuntes del capítulo 6, sección 6.6.1): el integrador de una bobina de Rogowski.

Bobina de M = 1 µH sobre una corriente de 1 kA eficaces a 50 Hz (i = Im sen ωt); integrador de la figura 6.35b)
con R = 40 kΩ y C = 100 nF. a) vo = −(M/RC)·i: escala de 0.25 V/kA. b) Un desplazamiento de 1 mV hace subir la
salida a razón de 1 mV/RC. c) Con Rf = 10 MΩ en paralelo con C, en cd queda un no inversor de ganancia
1 + Rf/R; a 50 Hz la corriente de C es ωRfC veces la de Rf.

Resultado de los apuntes: a) 0.444 V de pico en la bobina, 0.354 V de salida a corriente nominal y 10 V con 40 kA;
b) 0.25 V/s, 48 s hasta 12 V; c) 0.251 V en cd, ωRfC = 314.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    M, R, C, Rf = 1e-6, 40e3, 100e-9, 10e6  # H, Ω, F, Ω
    omega = 2 * math.pi * 50  # rad/s
    Im = 1e3 * math.sqrt(2)  # A, pico de 1 kA eficaces
    RC = R * C  # s
    desplazamiento = 1e-3  # V
    pendiente = desplazamiento / RC  # V/s
    return {
        'a) v bobina pico [V]': M * omega * Im,
        'a) escala [V/kA]': M / RC * 1e3,
        'a) vo pico nominal [V]': M / RC * Im,
        'a) vo pico en falla [V]': M / RC * 40e3,
        'b) pendiente [V/s]': pendiente,
        'b) t hasta 12 V [s]': 12 / pendiente,
        'c) vo en cd [V]': desplazamiento * (1 + Rf / R),
        'c) ωRfC': omega * Rf * C,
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
