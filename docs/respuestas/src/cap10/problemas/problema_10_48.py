"""Problema 10.48 (Alexander y Sadiku, 3.ª ed., sección 10.4): tres fuentes y análisis nodal.

Figura 10.93: fuente de 50 cos 2000t V entre S (+) y L; fuente de 2 sen 4000t A que entra en L; de S a T un
capacitor de 20 µF; de L a M un inductor de 40 mH; de M a T 80 Ω; de M a tierra 60 Ω; de T a R 100 Ω (io, de R
hacia T), y en R una fuente de 24 V de continua.

Continua: io = 24/(100 + 80 + 60) = 0.1 A. Para cada pulsación, con las otras fuentes anuladas, nodal con las
incógnitas VL, VM y VT (VS = VL + v1, R a tierra): io = −VT/100. A 2000 rad/s, −j25 Ω y j80 Ω; a 4000 rad/s,
−j12.5 Ω y j160 Ω. io en mA.
"""

import cmath
import math
import sys

import numpy as np


def corriente(w, v1, i1):
    """Io con la fuente de tensión v1 (entre S y L) y la de corriente i1 (hacia L), a la pulsación w."""
    YC, YL = 1j * w * 20e-6, 1 / (1j * w * 40e-3)
    # fmt: off
    #              VL           VM                      VT
    A = np.array([[YC + YL,     -YL,                    -YC],                   # supernodo S–L
                  [-YL,         YL + 1 / 80 + 1 / 60,   -1 / 80],               # nodo M
                  [-YC,         -1 / 80,                YC + 1 / 80 + 1 / 100]])  # nodo T
    # fmt: on
    VL, VM, VT = np.linalg.solve(A, np.array([i1 - YC * v1, 0, YC * v1]))
    return -VT / 100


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
    io_cc = 24 / (100 + 80 + 60)  # continua: capacitor abierto, inductor en corto
    Io2000 = corriente(2000, 50, 0) * 1e3  # sólo la fuente de 50 cos 2000t V
    Io4000 = corriente(4000, 0, -2j) * 1e3  # sólo la de 2 sen 4000t A = 2∠−90° A
    return {
        'io(t) [mA]': senoide((Io2000, 2000), (Io4000, 4000), constante=io_cc * 1e3),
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
