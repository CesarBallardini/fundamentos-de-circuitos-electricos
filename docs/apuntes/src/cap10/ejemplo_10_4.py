"""Ejemplo 10.4 (Alexander y Sadiku, 3.ª ed., sección 10.3, pp. 419–420): superlazo en ca.

Circuito de las figuras 10.9 y 10.10 (dado con impedancias), con cuatro lazos en sentido horario: lazo 1
(fuente de 10∠0° V, 8 Ω y −j2 Ω), lazo 2 (−j2 Ω, j5 Ω y la fuente de 3∠0° A, así que I2 = −3 A), lazo 3 (−j4 Ω,
8 Ω y la fuente de 4∠0° A) y lazo 4 (fuente de 4∠0° A, 6 Ω y j5 Ω). Los lazos 3 y 4 forman un superlazo:
I4 = I3 + 4.

Planteo: el sistema (10.4.7a) del libro, A·I = B. Vo es la tensión del capacitor de −j2 Ω: Vo = −j2(I1 − I2).
Con las corrientes de lazo se reconstruyen las tensiones de nodo, y la suma de las potencias complejas absorbidas
por los ocho elementos es cero.

Respuesta del libro: I1 = 3.618∠274.5° A, Vo = 9.756∠222.32° V (con I1 redondeado; su resultado con
MATLAB, −7.2138 − j6.5655 V, es el exacto: 9.754∠222.31° V).
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    # fmt: off
    #              I1       I2    I3       I4
    A = np.array([[8 - 2j,  2j,  -8,       0],        # lazo 1
                  [0,       1,    0,       0],        # lazo 2: I2 = −3
                  [-8,     -5j,   8 - 4j,  6 + 5j],   # superlazo 3-4
                  [0,       0,   -1,       1]])       # fuente de 4 A: I4 − I3 = 4
    # fmt: on
    I1, I2, I3, I4 = np.linalg.solve(A, np.array([10, -3, 0, 4]))
    Vo = -2j * (I1 - I2)
    # Tensiones de nodo (tierra abajo): ML entre la fuente de 10 V y el 8 Ω; MM = Vo; MR entre j5 Ω, 6 Ω y la fuente
    # de 3 A; T, el nodo superior (−j4 Ω, fuente de 4 A y 6 Ω).
    v_ml = 10
    v_mm = Vo
    v_mr = v_mm - 5j * (I2 - I4)
    v_t = v_ml + 4j * I3
    # Potencia compleja absorbida, S = ½·V·I* (fasores de pico), con la convención pasiva.
    S = [
        0.5 * (-4j) * abs(I3) ** 2,  # −j4 Ω
        0.5 * 8 * abs(I1 - I3) ** 2,  # 8 Ω
        0.5 * (-2j) * abs(I1 - I2) ** 2,  # −j2 Ω
        0.5 * 5j * abs(I2 - I4) ** 2,  # j5 Ω
        0.5 * 6 * abs(I4) ** 2,  # 6 Ω
        0.5 * v_ml * np.conj(-I1),  # fuente de 10 V: I1 sale por su +
        0.5 * (v_mm - v_t) * np.conj(4),  # fuente de 4 A: de MM a T por dentro
        0.5 * (0 - v_mr) * np.conj(3),  # fuente de 3 A: de tierra a MR por dentro
    ]
    suma = complex(sum(S))
    suma = complex(round(suma.real, 9) + 0.0, round(suma.imag, 9) + 0.0)  # sin el ruido de redondeo (ni −0)
    return {
        'I1 [A]': I1,
        'Vo [V]': Vo,
        'suma de potencias complejas absorbidas [VA]': suma,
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
