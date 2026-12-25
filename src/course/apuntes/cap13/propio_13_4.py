"""Ejemplo propio 13.4 (apuntes del capítulo 13, sección 13.7): el desfase de un banco Y-Δ de 132/13.2 kV.

Datos supuestos: tres monofásicos ideales, primarios en estrella con neutro a tierra (VAN = 76.21∠0° kV, secuencia
abc), secundarios en delta (el de la fase A entre a, con el punto, y b; el de la B entre b y c; el de la C entre c y
a); carga resistiva balanceada de 30 MW. n = 13.2/(132/√3); Vab = n VAN, VAB = √3 VAN∠30°. Comprobación: la potencia
con las magnitudes de los dos lados; d) la corriente circulante con un Yy0 en paralelo, |1∠0° − 1∠30°|/(2 uk).
"""

import cmath
import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    VH, VL, P, uk = 132e3, 13.2e3, 30e6, 0.10  # V, V, W, —
    VAN = VH / math.sqrt(3) + 0j
    n = VL / abs(VAN)
    VAB = math.sqrt(3) * VAN * cmath.rect(1, math.radians(30))
    Vab = n * VAN
    Van = Vab / math.sqrt(3) * cmath.rect(1, math.radians(-30))
    Ia = (P / (math.sqrt(3) * VL)) * Van / abs(Van)
    Iab = Ia / (math.sqrt(3) * cmath.rect(1, math.radians(-30)))
    IA = n * Iab
    dif = abs(1 - cmath.rect(1, math.radians(30)))
    return {
        'n': n,
        'VAB [kV]': VAB / 1000,
        'Vab [kV]': Vab / 1000,
        'Van [kV]': Van / 1000,
        'desfase Vab − VAB [°]': math.degrees(cmath.phase(Vab) - cmath.phase(VAB)),
        'Ia [A]': Ia,
        '|Ia| [A]': abs(Ia),
        'Iab [A]': Iab,
        'IA [A]': IA,
        'P con el lado de 132 kV [MW]': 3 * (VAN * IA.conjugate()).real / 1e6,
        'diferencia en vacío': dif,
        'corriente circulante': dif / (2 * uk),
        'desfase para la corriente nominal [°]': math.degrees(2 * math.asin(2 * uk / 2)),
        'R de la carga por fase [Ω]': VL**2 / P,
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
