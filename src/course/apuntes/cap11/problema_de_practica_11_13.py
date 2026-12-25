"""Problema de práctica 11.13 (Alexander y Sadiku, 3.ª ed., sección 11.7, p. 479): la potencia de cada rama.

Figura 11.25 (valores eficaces): la fuente V (+ arriba) alimenta por un resistor serie de 20 Ω el nodo b, del que
bajan la rama de 30 Ω y −j10 Ω y la de j20 Ω y 60 Ω. El resistor de 60 Ω absorbe 240 W y su corriente tiene fase
cero: I2 = √(240/60) = 2∠0° A. Vb = (60 + j20)I2, I1 = Vb/(30 − j10), I = I1 + I2 y V = 20I + Vb. Cada rama absorbe
|I|²Z. Comprobación: la potencia compleja de la fuente, V I*, es la suma de las tres.

Respuesta del libro: V = 240.67∠21.45° V rms; 20 Ω, 656 VA; 30 − j10 Ω, 480 − j160 VA; 60 + j20 Ω, 240 + j80 VA;
total 1376 − j80 VA.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R, Z1, Z2 = 20.0, 30 - 10j, 60 + 20j  # Ω
    I2 = math.sqrt(240 / 60) + 0j  # A rms, fase cero
    Vb = Z2 * I2
    I1 = Vb / Z1
    Ifuente = I1 + I2
    V = R * Ifuente + Vb
    S20 = abs(Ifuente) ** 2 * R
    S1 = abs(I1) ** 2 * Z1
    S2 = abs(I2) ** 2 * Z2
    return {
        'V [V]': V,
        'I [A]': Ifuente,
        'S 20 Ω [VA]': S20,
        'S rama 30 − j10 Ω [VA]': S1,
        'S rama 60 + j20 Ω [VA]': S2,
        'S total [VA]': V * Ifuente.conjugate(),
        'suma de las ramas [VA]': S20 + S1 + S2,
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
