"""Problema 10.28 (Alexander y Sadiku, 3.ª ed., sección 10.3): dos mallas con ramas RL y RC.

Figura 10.76: con ω = 4 rad/s: v1 = 10 cos 4t V con 1 Ω y 1 H en serie hasta el nodo A; de A a tierra 1 F y 1 Ω en
serie; de A al nodo B 1 H y 1 Ω, y en B la fuente v2 = 20 cos(4t − 30°) V.

Ramas: 1 + j4 Ω, 1 − j0.25 Ω (la común) y 1 + j4 Ω. Matriz de mallas de 2 × 2 con V = [v1, −v2].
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
    w = 4.0  # rad/s
    V2 = cmath.rect(20, math.radians(-30))
    Z1 = 1 + 1j * w * 1  # 1 Ω y 1 H
    Zm = 1 + 1 / (1j * w * 1)  # 1 Ω y 1 F, la rama común
    Z2 = 1 + 1j * w * 1
    # fmt: off
    #              I1         I2
    A = np.array([[Z1 + Zm,   -Zm],         # malla 1
                  [-Zm,       Zm + Z2]])    # malla 2
    # fmt: on
    I1, I2 = np.linalg.solve(A, np.array([10, -V2]))
    return {
        'I1 [A]': I1,
        'i1(t) [A]': senoide((I1, w)),
        'I2 [A]': I2,
        'i2(t) [A]': senoide((I2, w)),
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
