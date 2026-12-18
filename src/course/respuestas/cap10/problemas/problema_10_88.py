"""Problema 10.88 (Alexander y Sadiku, 3.ª ed., sección 10.8): dos fuentes controladas que acoplan dos partes.

Figura 10.130: con ω = 4 rad/s: la fuente de 6 cos 4t V, 4 Ω y 20 mF en serie llegan a una fuente controlada 0.5vo
(corriente io por esa rama); aparte, una fuente controlada 4io extrae corriente del nodo B hacia tierra; de B a
tierra 10 Ω; de B a C 2 H, y de C a tierra 25 mF, con la tensión vo.

Impedancias −j12.5, j8 y −j10 Ω. Incógnitas VB, VC e Io: LCK en B y en C, e Io = (6 − 0.5VC)/(4 − j12.5). Las
respuestas son funciones del tiempo: el programa las calcula con fasores.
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
    Zs = 4 + 1 / (1j * w * 20e-3)  # 4 − j12.5 Ω
    ZL = 1j * w * 2  # j8 Ω
    ZC = 1 / (1j * w * 25e-3)  # −j10 Ω
    # fmt: off
    #              VB                VC                 Io
    A = np.array([[1 / 10 + 1 / ZL,  -1 / ZL,           4],     # nodo B (sale 4·Io)
                  [-1 / ZL,          1 / ZL + 1 / ZC,   0],     # nodo C
                  [0,                0.5 / Zs,          1]])    # Io = (6 − 0.5·VC)/Zs
    # fmt: on
    VB, Vo, Io = np.linalg.solve(A, np.array([0, 0, 6 / Zs]))
    return {
        'vo(t) [V]': senoide((Vo, w)),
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
