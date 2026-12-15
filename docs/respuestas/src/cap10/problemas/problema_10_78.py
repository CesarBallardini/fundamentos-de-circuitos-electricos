"""Problema 10.78 (Alexander y Sadiku, 3.ª ed., sección 10.7): no inversor con una red RC en la entrada.

Figura 10.121: con ω = 400 rad/s: la fuente de 2 sen 400t V con 10 kΩ en serie llega al nodo A; de A a tierra
0.25 µF; de A a P 0.5 µF; de P a tierra 10 kΩ; P va a la entrada + de un no inversor de ganancia 1 + 40/20 = 3,
y de A a la salida hay 20 kΩ.

Fuente 2∠−90° V; −j10 kΩ y −j5 kΩ. Con Vo = 3VP, LCK en A y en P.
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
    w = 400.0  # rad/s
    Vs = -2j  # 2 sen 400t = 2 cos(400t − 90°)
    Y1 = 1j * w * 0.25e-6  # 0.25 µF
    Y2 = 1j * w * 0.5e-6  # 0.5 µF
    # fmt: off
    #              VA                                VP
    A = np.array([[1 / 10e3 + Y1 + Y2 + 1 / 20e3,    -Y2 - 3 / 20e3],     # nodo A (Vo = 3VP)
                  [Y2,                               -Y2 - 1 / 10e3]])    # nodo P
    # fmt: on
    VA, VP = np.linalg.solve(A, np.array([Vs / 10e3, 0]))
    Vo = 3 * VP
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
