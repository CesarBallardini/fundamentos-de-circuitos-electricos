"""Problema de práctica 13.4 (Alexander y Sadiku, 3.ª ed., sección 13.4, p. 571): impedancia de entrada.

Figura 13.25: fuente de 10∠0° V y 4 Ω en el primario, de j8 Ω (punto arriba); secundario de j10 Ω (punto abajo)
con −j6 Ω, 6 Ω y j4 Ω en serie; jωM = j3 Ω. Con (13.41), Zent = 4 + j8 + (ωM)²/Z22, Z22 = j10 − j6 + 6 + j4; los
puntos no intervienen. Comprobación: las dos ecuaciones de lazo resueltas juntas (I1 e I2 horarias entran por los
puntos: +jωM) y el balance de potencia.

Respuesta del libro: Zent = 8.58∠58.05° Ω, I = 1.165∠−58.05° A.
"""

import sys

import numpy as np


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, wM = 10.0, 3.0
    Z22 = 10j - 6j + 6 + 4j
    ZR = wM**2 / Z22
    Zent = 4 + 8j + ZR
    Ifuente = Vs / Zent
    # Por lazos: I1 entra por el punto del primario, e I2, horaria, sube por el secundario y entra por el suyo,
    # que está abajo: el término mutuo lleva signo más.
    # fmt: off
    Z = np.array([[4 + 8j,  1j * wM],
                  [1j * wM, Z22]])
    # fmt: on
    I1, I2 = (complex(x) for x in np.linalg.solve(Z, np.array([Vs, 0])))
    return {
        'Z22 [Ω]': Z22,
        'ZR [Ω]': ZR,
        'Zent [Ω]': Zent,
        'I [A]': Ifuente,
        'I1 por lazos [A]': I1,
        'I2 por lazos [A]': I2,
        'P fuente [W]': (Vs * Ifuente.conjugate()).real,
        'P resistores [W]': 4 * abs(I1) ** 2 + 6 * abs(I2) ** 2,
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
