"""Problema de práctica 11.7 (Alexander y Sadiku, 3.ª ed., sección 11.4, p. 469): valor eficaz de una onda triangular.

Figura 11.15: la corriente sube de 0 a 4 A entre t = 0 y 1 s y baja a 0 en t = 2 s; el período es T = 2 s. En el
primer tramo i = 4t, en el segundo i = 4(2 − t); los dos tramos aportan lo mismo a la integral del cuadrado,
∫₀¹ 16t² dt = 16/3. Irms² = (2 · 16/3)/2 y P = Irms² · 9 Ω. Comprobación: una rampa de pico Im tiene rms Im/√3.

Respuesta del libro: Irms = 2.309 A, P = 48 W.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    T, Im, R = 2.0, 4.0, 9.0  # s, A, Ω
    integral_tramo = Im**2 / 3  # ∫₀¹ (4t)² dt, igual en el tramo de bajada
    Irms = math.sqrt(2 * integral_tramo / T)
    return {
        'Irms [A]': Irms,
        'P 9 Ω [W]': Irms**2 * R,
        'Im/√3 [A]': Im / math.sqrt(3),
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
