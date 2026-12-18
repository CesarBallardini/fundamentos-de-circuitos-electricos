"""Ejemplo 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 463): la potencia promedio de cada elemento.

Figura 11.5, fasores de pico: la fuente de corriente de 4∠0° A (elemento 1) sube por la rama izquierda y su
corriente llega al nodo central por el resistor de 20 Ω (elemento 2); del nodo central bajan el inductor de j10 Ω
(elemento 3) y, por el capacitor de −j5 Ω (elemento 4), se llega a la fuente de 60∠30° V (elemento 5, + arriba).
LCK en el nodo central: 4 = Va/j10 + (Va − Vs)/(−j5). Con Va se obtienen la corriente del inductor, la del capacitor
(que entra a la fuente de tensión por su +) y la tensión de la fuente de corriente, V1 = 20·4 + Va. Cada potencia
absorbida es ½Re(V I*) con la convención pasiva; la fuente de corriente entrega su corriente por el + de V1.

Respuesta del libro: P1 = −367.8 W, P2 = 160 W, P3 = 0, P4 = 0, P5 = 207.8 W.
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = 4.0  # A, pico, fuente de corriente (elemento 1)
    Vs = cmath.rect(60, math.radians(30))  # V, pico, fuente de tensión (elemento 5)
    R, ZL, ZC = 20.0, 10j, complex(0, -5)  # Ω, elementos 2, 3 y 4
    Va = (Is + Vs / ZC) / (1 / ZL + 1 / ZC)  # LCK en el nodo central
    IL = Va / ZL  # baja por el inductor
    IC = (Va - Vs) / ZC  # por el capacitor, entra a la fuente de tensión por su +
    V1 = R * Is + Va  # tensión de la fuente de corriente, + arriba
    return {
        'P1 fuente de corriente [W]': -0.5 * (V1 * Is).real,
        'P2 20 Ω [W]': 0.5 * Is**2 * R,
        'P3 inductor [W]': 0.5 * abs(IL) ** 2 * ZL.real,
        'P4 capacitor [W]': 0.5 * abs(IC) ** 2 * ZC.real,
        'P5 fuente de tensión [W]': 0.5 * (Vs * IC.conjugate()).real,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
