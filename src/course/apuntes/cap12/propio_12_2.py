"""Ejemplo propio 12.2: el equivalente por fase de un alimentador de 13.2 kV (datos supuestos).

Barra de 13.2 kV de línea, 50 Hz; 8 km de línea de 0.30 + j0.38 Ω/km por fase; la planta, una estrella de impedancia
constante que a 13.2 kV tomaría 3 MVA con fp 0.9 inductivo: |ZY| = VL²/S. Equivalente por fase con Van = 13 200/√3.

Resultado de los apuntes: Ia = 123.74∠−27.41° A, VAN = 7186.9∠−1.57° V, VL = 12 448 V, caída 5.70 %,
S carga = 2401.2 + j1162.9 kVA, S barra = 2511.4 + j1302.6 kVA, pérdidas 110.2 kW y 139.6 kvar, rendimiento 95.6 %.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


VL, S, FP = 13_200.0, 3e6, 0.9  # barra, potencia de la planta a 13.2 kV y su factor de potencia
ZL = 8 * (0.30 + 0.38j)  # 8 km de línea, por fase


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    van = VL / math.sqrt(3)
    zy = fasor(VL**2 / S, math.degrees(math.acos(FP)))  # |ZY| = Vp²/(S/3) = VL²/S
    ia = van / (ZL + zy)
    v_an = ia * zy
    v_ab = v_an * (1 - fasor(1, -120))  # VAB = VAN − VBN
    s_carga = 3 * v_an * ia.conjugate()
    s_barra = 3 * van * ia.conjugate()
    return {
        'Van [V]': van,
        'ZY [Ω]': zy,
        'Ia [A]': ia,
        'VAN [V]': v_an,
        'VAB [V]': v_ab,
        'caída relativa': 1 - abs(v_an) / van,
        'S carga [kVA]': s_carga / 1e3,
        'S barra [kVA]': s_barra / 1e3,
        'S línea [kVA]': 3 * abs(ia) ** 2 * ZL / 1e3,
        'rendimiento': s_carga.real / s_barra.real,
    }


def main():
    """Imprime cada magnitud, «nombre = valor unidad»; un fasor, además, con su módulo y su ángulo."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω, ∠ y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: se imprime 0.
            real, imag = (x if abs(x) > 1e-9 * abs(valor) else 0.0 for x in (valor.real, valor.imag))
            modulo = f'{abs(valor):.6g} {unidad}'.rstrip()
            print(f'{nombre} = {real:.6g}{imag:+.6g}j {unidad}'.rstrip())
            print(f'{" " * len(nombre)} = {modulo} ∠ {math.degrees(math.atan2(imag, real)):.6g}°')
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
