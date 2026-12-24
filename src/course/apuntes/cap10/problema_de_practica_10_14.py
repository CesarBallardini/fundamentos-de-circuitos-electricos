"""Problema de práctica 10.14 (Alexander y Sadiku, 3.ª ed., sección 10.8, p. 437): dos fuentes de tensión flotantes.

Figura 10.40 (dada con impedancias): fuente de 4∠60° A (flecha hacia arriba) que entra al nodo N, del que baja 2 Ω;
de N, Ix hacia la derecha por 1 Ω y j2 Ω hasta el nodo X (tensión Vx), del que baja −j1 Ω; de X, j2 Ω y 1 Ω hasta
el nodo R, borne + de la fuente dependiente 4Ix; de N, por arriba, la fuente de 12∠0° V (+ del lado de N) hasta el
nodo T, unido a R por un capacitor de −j0.25 Ω.

Planteo: VT = VN − 12 (supernodo N-T) y VR = 4Ix, con Ix = (VN − Vx)/(1 + j2); quedan dos incógnitas, VN y Vx, con
la LCK del supernodo y la del nodo X. Comprobación: balance de potencia compleja, con la corriente de la fuente
dependiente obtenida de la LCK en R.

Respuesta del libro: Vx = 9.842∠44.78° V, Ix = 2.584∠158° A.
"""

import cmath
import math
import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = cmath.rect(4, math.radians(60))
    Zs = 1 + 2j  # cada rama de 1 Ω y j2 Ω
    yt = 1 / -0.25j  # el capacitor de −j0.25 Ω: j4 S
    k = 4 / Zs  # VR = 4Ix = k(VN − Vx)
    # fmt: off
    #              VN                              Vx
    A = np.array([[1 / 2 + 1 / Zs + yt * (1 - k),  -1 / Zs + yt * k],               # supernodo N-T
                  [-1 / Zs - k / Zs,               1 / Zs + 1 / -1j + (1 + k) / Zs]])  # nodo X
    # fmt: on
    VN, Vx = np.linalg.solve(A, np.array([Is + 12 * yt, 0]))
    Ix = (VN - Vx) / Zs
    VT, VR = VN - 12, 4 * Ix
    # Comprobación: potencia compleja absorbida por cada elemento (S = ½VI*), con la corriente de la fuente
    # dependiente de la LCK en R (llega por la rama de X y por el capacitor; baja por la fuente).
    I12 = (VT - VR) * yt  # de N a T por dentro de la fuente de 12 V
    Iout = (Vx - VR) / Zs + I12
    S = [
        0.5 * abs(VN) ** 2 / 2,  # 2 Ω
        0.5 * Zs * abs(Ix) ** 2,  # rama de N a X
        0.5 * -1j * abs(Vx) ** 2 / 1,  # −j1 Ω (|V|²/Z*)
        0.5 * Zs * abs((Vx - VR) / Zs) ** 2,  # rama de X a R
        0.5 * -0.25j * abs(I12) ** 2,  # −j0.25 Ω
        -0.5 * VN * Is.conjugate(),  # fuente de 4∠60° A (entrega)
        0.5 * (VN - VT) * I12.conjugate(),  # fuente de 12 V: I12 entra por su +
        0.5 * VR * Iout.conjugate(),  # fuente 4Ix: Iout entra por su +
    ]
    suma = complex(sum(S))
    suma = complex(round(suma.real, 9) + 0.0, round(suma.imag, 9) + 0.0)
    return {'Vx [V]': complex(Vx), 'Ix [A]': complex(Ix), 'suma de potencias complejas absorbidas [VA]': suma}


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
