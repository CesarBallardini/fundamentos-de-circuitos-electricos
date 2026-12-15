"""Ejemplo 10.3 (Alexander y Sadiku, 3.ª ed., sección 10.3, pp. 417–418): análisis de lazo en ca.

Circuito de la figura 10.7 (dado con impedancias), con tres lazos en sentido horario: lazo 1 (8 Ω,
j10 Ω y el −j2 Ω inferior), lazo 2 (los dos −j2 Ω, 4 Ω y la fuente de 20∠90° V) y lazo 3 (fuente de 5∠0° A,
−j2 Ω superior y j10 Ω). La fuente de corriente sólo pertenece al lazo 3, así que I3 = 5 A.

Planteo: las ecuaciones (10.3.1) y (10.3.2) del libro y la del lazo 3, en forma matricial Z·I = V. Io es la
corriente que sube por la fuente de 20∠90° V: Io = −I2. Con las corrientes de lazo se reconstruyen las tensiones de
nodo, y la suma de las potencias complejas absorbidas por los siete elementos es cero.

Respuesta del libro: I2 = 6.12∠−35.22° A, Io = 6.12∠144.78° A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    e = 20j  # 20∠90° V
    # fmt: off
    #              I1        I2       I3
    Z = np.array([[8 + 8j,   2j,     -10j],   # lazo 1: (8 + j10 − j2)I1 + j2·I2 − j10·I3 = 0
                  [2j,       4 - 4j,  2j],    # lazo 2: j2·I1 + (4 − j4)I2 + j2·I3 = −20∠90°
                  [0,        0,       1]])    # lazo 3: I3 = 5 (fuente de corriente)
    # fmt: on
    I1, I2, I3 = np.linalg.solve(Z, np.array([0, -e, 5]))
    # Tensiones de nodo (tierra abajo) para la potencia de la fuente de corriente: E, entre los dos −j2 Ω;
    # A, arriba a la izquierda (terminal superior de la fuente de 5 A); B, entre la fuente de 5 A y el 8 Ω.
    v_e = -2j * (I1 - I2)
    v_a = v_e + (-2j) * (I3 - I2)
    v_b = v_e + 10j * (I1 - I3)
    # Potencia compleja absorbida, S = ½·V·I* (fasores de pico), con la convención pasiva.
    S = [
        0.5 * 8 * abs(I1) ** 2,  # 8 Ω
        0.5 * 10j * abs(I1 - I3) ** 2,  # j10 Ω
        0.5 * (-2j) * abs(I1 - I2) ** 2,  # −j2 Ω inferior
        0.5 * (-2j) * abs(I3 - I2) ** 2,  # −j2 Ω superior
        0.5 * 4 * abs(I2) ** 2,  # 4 Ω
        0.5 * e * np.conj(I2),  # fuente de 20∠90° V: I2 entra por su +
        0.5 * (v_b - v_a) * np.conj(5),  # fuente de 5 A: la corriente va de B a A por dentro
    ]
    suma = complex(sum(S))
    suma = complex(round(suma.real, 9) + 0.0, round(suma.imag, 9) + 0.0)  # sin el ruido de redondeo (ni −0)
    return {
        'I2 [A]': I2,
        'Io [A]': -I2,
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
