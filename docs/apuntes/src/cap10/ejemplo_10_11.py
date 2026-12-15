"""Ejemplo 10.11 (Alexander y Sadiku, 3.ª ed., sección 10.7, p. 431): un amplificador operacional con dos capacitores.

Circuito de la figura 10.31, con vs = 3 cos 1000t V: la fuente y 10 kΩ llegan al nodo 1, del que baja
un capacitor de 0.2 µF; del nodo 1, 10 kΩ hasta la entrada inversora (a 0 V) y 20 kΩ hasta la salida; entre la
entrada inversora y la salida, 0.1 µF.

Con ω = 1000 rad/s los capacitores son −j5 kΩ y −j10 kΩ. LCK en el nodo 1 y en la entrada inversora, con
incógnitas V1 y Vo.

Respuesta del libro: Vo = 1.029∠59.04° V, vo = 1.029 cos(1000t + 59.04°) V.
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
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 1000.0  # rad/s
    Y1 = 1j * w * 0.2e-6  # 0.2 µF
    Y2 = 1j * w * 0.1e-6  # 0.1 µF
    # fmt: off
    #              V1                                    Vo
    A = np.array([[1 / 10e3 + Y1 + 1 / 10e3 + 1 / 20e3,  -1 / 20e3],   # nodo 1
                  [1 / 10e3,                             Y2]])         # entrada inversora, a 0 V
    # fmt: on
    V1, Vo = np.linalg.solve(A, np.array([3 / 10e3, 0]))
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
