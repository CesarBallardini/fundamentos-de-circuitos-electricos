"""Ejemplo 10.7 (Alexander y Sadiku, 3.ª ed., sección 10.5, p. 425): transformación de fuentes.

Circuito de la figura 10.17: fuente de 20∠−90° V con 5 Ω en serie hasta un nodo del que baja una rama de
3 + j4 Ω; de ese nodo siguen 4 Ω y −j13 Ω en serie hasta un resistor de 10 Ω a tierra, con la tensión Vx.

La fuente de tensión con 5 Ω pasa a −j4 A en paralelo con 5 Ω; el paralelo con 3 + j4 Ω es 2.5 + j1.25 Ω; de
vuelta a fuente de tensión, −j4(2.5 + j1.25) = 5 − j10 V; y el divisor con el resto del lazo da Vx.

Respuesta del libro: Vx = 5.519∠−28° V.
"""

import cmath
import math
import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = cmath.rect(20, math.radians(-90)) / 5  # −j4 A
    Zp = par(5, 3 + 4j)  # 2.5 + j1.25 Ω
    Vs = Is * Zp  # de vuelta a fuente de tensión: 5 − j10 V
    Vx = Vs * 10 / (Zp + 4 - 13j + 10)
    return {
        'Vx [V]': Vx,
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
