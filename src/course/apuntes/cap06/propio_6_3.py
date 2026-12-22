"""Ejemplo propio 6.3 (apuntes del capítulo 6, sección 6.3): desbalance en un banco de capacitores de 33 kV.

Cada fase de un banco en estrella de 33 kV tiene dos grupos en serie, A y B, de cuatro unidades de 5 µF en
paralelo. Con una o dos unidades fuera en A, la tensión de fase (33/√3 kV eficaces) se reparte en razón inversa a
las capacitancias: vA = V·CB/(CA + CB). Al final, la sobretensión con 12 unidades por grupo y una fuera.

Resultado de los apuntes: normal, 9.53 kV por grupo y 10 µF; una fuera, vA = 10.89 kV, vB = 8.17 kV (14.3 % de
sobretensión), 8.57 µF; dos fuera, vA = 12.70 kV (33 %), 6.67 µF; con 12 por grupo, 1.043 veces.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V = 33e3 / math.sqrt(3)  # V eficaces de fase
    CB = 20e-6  # F, grupo B completo
    resultado = {}
    for caso, n in (('normal', 4), ('una fuera', 3), ('dos fuera', 2)):
        CA = n * 5e-6
        vA = V * CB / (CA + CB)
        resultado[f'{caso}: vA [kV]'] = vA / 1e3
        resultado[f'{caso}: vB [kV]'] = (V - vA) / 1e3
        resultado[f'{caso}: sobretensión [%]'] = (vA / (V / 2) - 1) * 100
        resultado[f'{caso}: C fase [µF]'] = CA * CB / (CA + CB) * 1e6
    resultado['12 por grupo: factor'] = 2 * 12 / 23  # 11 unidades frente a 12: 12·2/(11 + 12)
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
