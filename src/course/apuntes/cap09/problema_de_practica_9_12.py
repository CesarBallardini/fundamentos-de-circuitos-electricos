"""Problema de práctica 9.12 (Alexander y Sadiku, 3.ª ed., sección 9.7, p. 396): una delta dentro de la red.

Figura 9.30: la fuente de 30∠0° V alimenta el nodo superior a; a-b: j4 Ω, a-c: −j3 Ω, b-c: 8 + j5 Ω forman
una delta; b-referencia: 5 − j2 Ω y c-referencia: 10 Ω. La delta pasa a estrella (centro n) y el circuito se
reduce con serie y paralelo: Z = Zan + (Zbn + 5 − j2) ∥ (Zcn + 10), I = 30/Z.

Respuesta del libro: 6.364∠3.802° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del problema, con la unidad en la clave."""
    Zab, Zac, Zbc = 4j, -3j, 8 + 5j
    suma = Zab + Zac + Zbc  # 8 + j6 Ω
    Zan, Zbn, Zcn = Zab * Zac / suma, Zab * Zbc / suma, Zac * Zbc / suma
    rama_b, rama_c = Zbn + 5 - 2j, Zcn + 10
    Z = Zan + rama_b * rama_c / (rama_b + rama_c)
    return {'Zan [Ω]': Zan, 'Zbn [Ω]': Zbn, 'Zcn [Ω]': Zcn, 'Z [Ω]': Z, 'I [A]': 30 / Z}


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
