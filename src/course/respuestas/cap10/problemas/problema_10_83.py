"""Problema 10.83 (Alexander y Sadiku, 3.ª ed., sección 10.8): análisis nodal a 159.2 Hz.

Figura 10.125: con ω = 10³ rad/s: fuente is = 2 cos 10³t A que entra en el nodo T; de T a R 2 Ω; de T a tierra 4 Ω;
de T a B 6 Ω; de B a R 8 Ω; de B a tierra 10 mH; de R a tierra 4 µF, con la tensión vo.

Impedancias j10 Ω y −j250 Ω; análisis nodal en T, B y R (el libro lo pide con PSpice, a f = 159.2 Hz).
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
    ZL = 1j * w * 10e-3  # j10 Ω
    ZC = 1 / (1j * w * 4e-6)  # −j250 Ω
    # fmt: off
    #              VT                   VB                       VR
    A = np.array([[1 / 2 + 1 / 4 + 1 / 6, -1 / 6,                -1 / 2],                   # nodo T
                  [-1 / 6,             1 / 6 + 1 / 8 + 1 / ZL,   -1 / 8],                   # nodo B
                  [-1 / 2,             -1 / 8,                   1 / 2 + 1 / 8 + 1 / ZC]])  # nodo R
    # fmt: on
    VT, VB, Vo = np.linalg.solve(A, np.array([2, 0, 0]))
    return {
        'Vo [V]': Vo,
        'vo(t) [V]': senoide((Vo, w)),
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
