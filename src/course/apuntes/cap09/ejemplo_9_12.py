"""Ejemplo 9.12 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 395): una delta dentro de la red.

Figura 9.28: 50∠0° V y 12 Ω en serie hasta el nodo a; a–b j4 Ω; a–c 2 Ω y −j4 Ω en serie; b–c 8 Ω;
b–0 −j3 Ω; c–0 j6 Ω y 8 Ω en serie. La delta a-b-c pasa a estrella (cada rama, el producto de las dos que llegan a
su vértice dividido por la suma de las tres) y el resto se reduce en serie y paralelo.

Respuesta del libro: I = 3.666∠−4.204° A.
"""

import cmath
import math
import sys


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    Zab, Zac, Zbc = 4j, 2 - 4j, 8.0
    suma = Zab + Zac + Zbc
    Zan, Zbn, Zcn = Zab * Zac / suma, Zab * Zbc / suma, Zac * Zbc / suma  # estrella equivalente
    Z = 12 + Zan + par(Zbn - 3j, Zcn + 8 + 6j)
    return {'I [A]': 50 / Z}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
