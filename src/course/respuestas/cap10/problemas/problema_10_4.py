"""Problema 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.2): fuente controlada y resonancia paralelo.

Figura 10.53: con ω = 10³ rad/s: fuente de 50 cos 10³t V, resistor de 2 kΩ hasta el nodo A (corriente i1);
de A a tierra un inductor de 0.5 H; de A al nodo B un capacitor de 2 µF, y en B una fuente de tensión
controlada 30i1 a tierra.

Fasores: j500 Ω y −j500 Ω. Incógnitas VA e I1: I1 = (50 − VA)/2000 y la LCK en A,
I1 = VA/(j500) + (VA − 30I1)/(−j500). Las dos admitancias de VA se anulan (el inductor y el capacitor resuenan a
10³ rad/s), la segunda ecuación queda (1 + 30/(−j500))I1 = 0 y entonces I1 = 0: no circula corriente.
El sistema resuelto deja un residuo de redondeo en I1; se lo lleva a cero, como el resultado exacto.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w = 1e3  # rad/s
    ZL = 1j * w * 0.5  # j500 Ω
    ZC = 1 / (1j * w * 2e-6)  # −j500 Ω
    # fmt: off
    #              VA                  I1
    A = np.array([[1,                  2000],               # I1 = (50 − VA)/2000
                  [-(1 / ZL + 1 / ZC), 1 + 30 / ZC]])       # LCK en A, con VB = 30·I1
    # fmt: on
    VA, I1 = np.linalg.solve(A, np.array([50, 0]))
    if abs(I1) < 1e-12:  # el resultado exacto es I1 = 0
        I1 = 0.0
    return {
        'I1 [A]': I1,
        'i1(t) [A]': I1,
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
