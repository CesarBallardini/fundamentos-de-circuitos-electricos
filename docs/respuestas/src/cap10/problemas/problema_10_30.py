"""Problema 10.30 (Alexander y Sadiku, 3.ª ed., sección 10.3): tres mallas con dos fuentes.

Figura 10.78: con ω = 100 rad/s: vs1 = 120∠90° V con 20 Ω en serie hasta el nodo A; de A a tierra 300 mH; de A a
B 400 mH; de B a tierra 50 µF (tensión vo); de B a C 200 mH y 10 Ω, y en C la fuente vs2 = 80∠0° V.

Impedancias j30, j40, −j200 y 10 + j20 Ω; tres mallas horarias con V = [vs1, 0, −vs2]; vo = −j200(I2 − I3).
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
    w = 100.0  # rad/s
    Vs1 = 120j  # 120∠90° V
    Vs2 = 80.0
    a = 1j * w * 0.3  # j30 Ω
    b = 1j * w * 0.4  # j40 Ω
    c = 1 / (1j * w * 50e-6)  # −j200 Ω
    d = 1j * w * 0.2 + 10  # 10 + j20 Ω
    # fmt: off
    #              I1        I2           I3
    A = np.array([[20 + a,   -a,          0],         # malla 1
                  [-a,       a + b + c,   -c],        # malla 2
                  [0,        -c,          c + d]])    # malla 3
    # fmt: on
    I1, I2, I3 = np.linalg.solve(A, np.array([Vs1, 0, -Vs2]))
    Vo = c * (I2 - I3)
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
