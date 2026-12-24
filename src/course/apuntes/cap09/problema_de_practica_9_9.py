"""Problema de práctica 9.9 (Alexander y Sadiku, 3.ª ed., sección 9.5, p. 389): un circuito RL serie.

Figura 9.17: vs = 5 sen 10t V en serie con 4 Ω y 0.2 H; v es la tensión del inductor. En coseno,
Vs = 5∠−90° V; a ω = 10 rad/s el inductor es j2 Ω: I = Vs/(4 + j2) y V = j2 I. Las fases en seno son las de
coseno más 90°.

Respuesta del libro: v = 2.236 sen(10t + 63.43°) V, i = 1.118 sen(10t − 26.57°) A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    omega = 10.0
    ZL = 1j * omega * 0.2  # j2 Ω
    Vs = fasor(5, -90)  # 5 sen 10t = 5 cos(10t − 90°)
    I_fasor = Vs / (4 + ZL)
    V = ZL * I_fasor
    return {
        'I [A]': I_fasor,
        'V [V]': V,
        'φi en seno [°]': math.degrees(cmath.phase(I_fasor)) + 90,
        'φv en seno [°]': math.degrees(cmath.phase(V)) + 90,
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
