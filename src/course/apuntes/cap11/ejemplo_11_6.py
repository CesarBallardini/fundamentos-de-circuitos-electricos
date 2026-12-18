"""Ejemplo 11.6 (Alexander y Sadiku, 3.ª ed., sección 11.3, p. 467): la carga resistiva que extrae la máxima potencia.

Figura 11.11: la fuente de 150∠30° V (pico) alimenta, por 40 Ω y −j30 Ω en serie, un nodo del que bajan un
inductor de j20 Ω y la carga resistiva RL. Con la fuente pasivada, ZTh = (40 − j30) ∥ j20; VTh es la tensión del
inductor sin carga, por divisor. Si la carga sólo puede ser un resistor, la óptima es RL = |ZTh| (ecuación 11.21),
y recibe P = ½|VTh/(ZTh + RL)|²·RL.

Respuesta del libro: RL = 24.25 Ω, P = 39.29 W (calculada con |I| = 1.8 A).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs = cmath.rect(150, math.radians(30))  # V, pico
    Z1, ZL = 40 - 30j, 20j  # Ω
    ZTh = Z1 * ZL / (Z1 + ZL)
    VTh = Vs * ZL / (Z1 + ZL)  # divisor de tensión
    RL = abs(ZTh)
    I_carga = VTh / (ZTh + RL)
    return {'ZTh [Ω]': ZTh, 'RL [Ω]': RL, 'P [W]': 0.5 * abs(I_carga) ** 2 * RL}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
