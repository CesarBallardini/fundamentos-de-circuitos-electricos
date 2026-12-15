"""Problema 10.26 (Alexander y Sadiku, 3.ª ed., sección 10.3): dos mallas con una fuente en seno.

Figura 10.74: con ω = 10³ rad/s: fuente de 10 cos 10³t V con 2 kΩ en serie hasta el nodo A; de A a tierra un
inductor de 0.4 H (corriente io, hacia abajo); de A a B un capacitor de 1 µF, y en B la fuente de 20 sen 10³t V.

Fasores: j400 Ω, −j1000 Ω y 20∠−90° V. Mallas: (2000 + j400)I1 − j400I2 = 10 y −j400I1 − j600I2 = −20∠−90°;
io = I1 − I2, en mA.
"""

import cmath
import math
import sys

import numpy as np


def numero(x):
    """El número x con 4 cifras significativas, como lo escribe KaTeX (una potencia de 10 como «×10^n»)."""
    if abs(x) < 1e-12:
        return '0'
    texto = f'{x:.4g}'
    if 'e' in texto:
        mantisa, exponente = texto.split('e')
        return rf'{mantisa}\times 10^{{{int(exponente)}}}'
    return texto


def coseno(fasor, omega):
    """El término |X|cos(ωt + ∠X) del fasor X (valor pico, referencia coseno), en KaTeX."""
    if omega == 1:
        variable = 't'
    elif omega >= 1e4 and math.log10(omega).is_integer():
        variable = f'10^{{{int(math.log10(omega))}}}t'
    else:
        variable = f'{numero(omega)}t'
    fase = math.degrees(cmath.phase(fasor))
    fase = 180.0 if fase <= -180.0 + 1e-9 else round(fase, 10)  # el ángulo en (−180°, 180°]
    if abs(fase) >= 1e-9:
        signo = '-' if fase < 0 else '+'
        variable = rf'{variable} {signo} {numero(abs(fase))}^\circ'
    amplitud = numero(abs(fasor))
    return rf'{"" if amplitud == "1" else amplitud}\cos({variable})'


def senoide(*terminos, constante=0.0):
    """La función del tiempo constante + Σ|X|cos(ωt + ∠X) en KaTeX, entre signos de dólar; terminos: (X, ω)."""
    partes = [numero(constante)] if abs(constante) > 1e-12 else []
    partes += [coseno(x, omega) for x, omega in terminos if abs(x) > 1e-12]
    return '$' + ' + '.join(partes) + '$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 1e3  # rad/s
    V2 = -20j  # 20 sen 10³t = 20 cos(10³t − 90°)
    ZL = 1j * w * 0.4  # j400 Ω
    ZC = 1 / (1j * w * 1e-6)  # −j1000 Ω
    # fmt: off
    #              I1            I2
    A = np.array([[2000 + ZL,    -ZL],         # malla 1
                  [-ZL,          ZL + ZC]])    # malla 2
    # fmt: on
    I1, I2 = np.linalg.solve(A, np.array([10, -V2]))
    Io_mA = (I1 - I2) * 1e3
    return {
        'Io [mA]': Io_mA,
        'io(t) [mA]': senoide((Io_mA, w)),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
