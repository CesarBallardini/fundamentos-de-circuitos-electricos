"""Problema 10.12 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente controlada entre dos nodos.

Figura 10.61: con ω = 10³ rad/s: fuente de 20 sen 1000t A que entra en el nodo A; de A a tierra 20 Ω; de A a B
un resistor de 10 Ω y una fuente controlada 2io que va de A hacia B; de B a tierra un capacitor de 50 µF y un
inductor de 10 mH, cuya corriente es io.

Fasores: la fuente es 20∠−90° A; −j20 Ω y j10 Ω. Incógnitas VA, VB e Io, con Io = VB/(j10).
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
    Is = -20j  # 20 sen 1000t = 20 cos(1000t − 90°)
    ZC = 1 / (1j * w * 50e-6)  # −j20 Ω
    ZL = 1j * w * 10e-3  # j10 Ω
    # fmt: off
    #              VA              VB                Io
    A = np.array([[1 / 20 + 1 / 10, -1 / 10,           2],    # nodo A (sale 2·Io)
                  [-1 / 10,       1 / 10 + 1 / ZC,   -1],     # nodo B (entra 2·Io, sale Io)
                  [0,             1 / ZL,            -1]])    # Io = VB/(j10)
    # fmt: on
    VA, VB, Io = np.linalg.solve(A, np.array([Is, 0, 0]))
    return {
        'Io [A]': Io,
        'io(t) [A]': senoide((Io, w)),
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
