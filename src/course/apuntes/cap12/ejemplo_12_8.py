"""Ejemplo 12.8 (Alexander y Sadiku, 3.ª ed., sección 12.7, pp. 523–525): dos cargas a 240 kV y la corrección del fp.

Carga 1: 30 kW con fp 0.6 en atraso; carga 2: 45 kvar con fp 0.8 en atraso; línea de 240 kV rms a 60 Hz,
secuencia abc. Se suman las potencias complejas; IL = |S|/(√3·VL) y, con Van de referencia, Ia se atrasa el
ángulo de S. Para llevar el fp a 0.9 en atraso: QC = P(tan θ − tan θ'), un tercio en cada capacitor de la delta,
que está a la tensión de línea: C = QC/3/(ω·VL²).

Respuesta del libro: S = 90 + j85 kVA, fp = 0.727; IL = 297.82 mA, Ia = 297.82∠−43.36°, Ib = 297.82∠−163.36°, Ic =
297.82∠76.64° mA; QC = 41.4 kvar, 13.8 kvar por capacitor, C = 635.5 pF.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    s1 = complex(30e3, 30e3 * math.tan(math.acos(0.6)))  # 30 kW con fp 0.6 en atraso
    s2 = complex(45e3 / math.tan(math.acos(0.8)), 45e3)  # 45 kvar con fp 0.8 en atraso
    s = s1 + s2
    il = abs(s) / (math.sqrt(3) * 240e3)
    ia = fasor(il, -math.degrees(cmath.phase(s)))  # Van de referencia
    qc = s.real * (math.tan(cmath.phase(s)) - math.tan(math.acos(0.9)))
    return {
        'S [VA]': s,
        'fp': s.real / abs(s),
        'IL [mA]': il * 1e3,
        'Ia [mA]': ia * 1e3,
        'Ib [mA]': ia * fasor(1, -120) * 1e3,
        'Ic [mA]': ia * fasor(1, 120) * 1e3,
        'QC [kvar]': qc / 1e3,
        'QC por capacitor [kvar]': qc / 3 / 1e3,
        'C [pF]': qc / 3 / (2 * math.pi * 60 * 240e3**2) * 1e12,
        'fp con el banco': s.real / abs(s - 1j * qc),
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
