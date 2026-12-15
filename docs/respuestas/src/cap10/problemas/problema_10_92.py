"""Problema 10.92 (Alexander y Sadiku, 3.ª ed., sección 10.9): oscilador con un tanque LC.

Figura 10.134: un no inversor de ganancia 1 + 1M/100k = 11 se realimenta con Ro desde la salida hasta la entrada +,
de la que bajan 10 µH, 2 nF y 10 kΩ en paralelo.

El tanque es resistivo (10 kΩ) en ω0 = 1/√(LC); la oscilación se sostiene si 11·10k/(10k + Ro) = 1, es decir
Ro = 10 kΩ·(11 − 1) = 100 kΩ (el valor límite: con Ro mayor la ganancia de lazo es menor que 1).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, C = 10e-6, 2e-9
    ganancia = 1 + 1e6 / 100e3
    Ro_k = 10 * (ganancia - 1)  # 11·10/(10 + Ro) = 1
    f0_MHz = 1 / (2 * math.pi * math.sqrt(L * C)) / 1e6
    return {
        'a) Ro [kΩ]': Ro_k,
        'b) f0 [MHz]': f0_MHz,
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
