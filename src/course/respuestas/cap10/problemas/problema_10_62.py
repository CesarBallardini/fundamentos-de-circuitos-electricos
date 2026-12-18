"""Problema 10.62 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin visto por una carga y su tensión.

Figura 10.105: con ω = 1 rad/s: fuente de 12 cos t V con 4 Ω en serie hasta el nodo A (corriente io); de A a tierra
1/4 F; de A a B un inductor de 2 H y una fuente controlada 3io que va de A hacia B; de B a tierra 1/8 F y la
carga de 2 Ω, sobre la que está vo.

Impedancias −j4, j2 y −j8 Ω. Sin la carga, incógnitas VA, VB e Io: LCK en A y en B, e Io = (12 − VA)/4. El mismo
sistema da Vth (la fuente de 12 V) y Zth (fuente anulada y 1 A que entra en B). vo = Vth·2/(2 + Zth).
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
    w = 1.0  # rad/s
    YA = 1 / (-4j) + 1 / (2j)  # 1/4 F y 2 H desde A
    # fmt: off
    #              VA          VB                        Io
    A = np.array([[YA,         -1 / (2j),                2],     # nodo A (sale 3·Io, entra Io)
                  [-1 / (2j),  1 / (2j) + 1 / (-8j),     -3],    # nodo B (entra 3·Io)
                  [1 / 4,      0,                        1]])    # Io = (12 − VA)/4
    # fmt: on
    Vth = np.linalg.solve(A, np.array([0, 0, 12 / 4]))[1]  # sin carga
    Zth = np.linalg.solve(A, np.array([0, 1, 0]))[1]  # fuente anulada y 1 A en B
    Vo = Vth * 2 / (2 + Zth)
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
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
