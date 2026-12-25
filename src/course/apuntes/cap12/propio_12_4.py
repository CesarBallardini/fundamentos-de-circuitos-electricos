"""Ejemplo propio 12.4: un banco de capacitores en delta y su equivalente en estrella (datos supuestos).

Planta de 150 kW con fp 0.75 inductivo en 220/380 V, 50 Hz; el banco lleva el fp a 0.95. QC = P(tan θ1 − tan θ2);
cada capacitor entrega QC/3 = ωCV² con la tensión de línea (delta) o la de fase (estrella).

Resultado de los apuntes: QC = 82.98 kvar, CΔ = 609.8 µF, CY = 1829 µF, corriente de cada capacitor 72.79 A (delta)
y 126.08 A (estrella), IL = 303.87 A sin el banco y 239.90∠−18.19° A con él, ZY = 0.5415 + j0.4776 Ω,
B = 0.5747 S por fase.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


P, VL, F = 150e3, 380.0, 50.0  # potencia de la planta, tensión de línea, frecuencia
FP1, FP2 = 0.75, 0.95  # factor de potencia sin y con el banco


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    w = 2 * math.pi * F
    vp = VL / math.sqrt(3)
    q1 = P * math.tan(math.acos(FP1))
    q2 = P * math.tan(math.acos(FP2))
    qc = q1 - q2
    c_delta = qc / 3 / (w * VL**2)
    c_y = qc / 3 / (w * vp**2)
    zy = vp**2 / (complex(P, q1) / 3).conjugate()  # la planta por fase, ZY = Vp²/S*
    il_con = vp / zy + 1j * w * c_y * vp  # planta más banco, con Van = Vp∠0°
    return {
        'Q1 [kvar]': q1 / 1e3,
        'Q2 [kvar]': q2 / 1e3,
        'QC [kvar]': qc / 1e3,
        'CΔ [µF]': c_delta * 1e6,
        'CY [µF]': c_y * 1e6,
        'I de cada capacitor en delta [A]': w * c_delta * VL,
        'I de cada capacitor en estrella [A]': w * c_y * vp,
        'IL sin el banco [A]': P / FP1 / (math.sqrt(3) * VL),
        'IL con el banco [A]': math.hypot(P, q2) / (math.sqrt(3) * VL),
        'ZY de la planta [Ω]': zy,
        'Ia con el banco [A]': il_con,
        'B [S]': w * c_y,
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
