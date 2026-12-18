"""Problema 10.10 (Alexander y Sadiku, 3.ª ed., sección 10.2): transconductancia de ganancia grande.

Figura 10.59: con ω = 2000 rad/s: fuente de 36 sen 2000t A que entra en el nodo A; de A a tierra 2 kΩ y 50 mH
(tensión vx); de A al nodo B un capacitor de 2 µF; de B a tierra una fuente controlada 0.1vx (sale de B) y un
resistor de 4 kΩ (tensión vo).

Fasores: la fuente es 36∠−90° A; j100 Ω y −j250 Ω. LCK en A: Is = VA/2000 + VA/(j100) + (VA − VB)/(−j250);
en B: (VA − VB)/(−j250) = 0.1VA + VB/4000.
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
    w = 2e3  # rad/s
    Is = -36j  # 36 sen ωt = 36 cos(ωt − 90°)
    ZL = 1j * w * 50e-3  # j100 Ω
    ZC = 1 / (1j * w * 2e-6)  # −j250 Ω
    # fmt: off
    #              VA                              VB
    A = np.array([[1 / 2000 + 1 / ZL + 1 / ZC,     -1 / ZC],              # nodo A
                  [-1 / ZC + 0.1,                   1 / ZC + 1 / 4000]])   # nodo B (sale 0.1·VA)
    # fmt: on
    VA, Vo = np.linalg.solve(A, np.array([Is, 0]))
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
