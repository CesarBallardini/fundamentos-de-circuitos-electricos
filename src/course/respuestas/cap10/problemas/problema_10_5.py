"""Problema 10.5 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente de tensión controlada por corriente.

Figura 10.54: con ω = 4000 rad/s: fuente de 25 cos 4000t V, resistor de 2 kΩ hasta el nodo A (corriente io); de
A a tierra un inductor de 0.25 H; de A al nodo B un capacitor de 2 µF, y en B una fuente controlada 10io a
tierra (io en amperes).

Fasores: j1000 Ω y −j125 Ω. Incógnitas VA e Io: Io = (25 − VA)/2000 y la LCK en A,
Io = VA/(j1000) + (VA − 10Io)/(−j125). Io se da en mA.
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
    w = 4e3  # rad/s
    ZL = 1j * w * 0.25  # j1000 Ω
    ZC = 1 / (1j * w * 2e-6)  # −j125 Ω
    # fmt: off
    #              VA                  Io
    A = np.array([[1,                  2000],               # Io = (25 − VA)/2000
                  [-(1 / ZL + 1 / ZC), 1 + 10 / ZC]])       # LCK en A, con VB = 10·Io
    # fmt: on
    VA, Io = np.linalg.solve(A, np.array([25, 0]))
    Io_mA = Io * 1e3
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
