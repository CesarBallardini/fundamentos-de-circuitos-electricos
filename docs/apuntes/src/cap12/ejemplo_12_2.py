"""Ejemplo 12.2 (Alexander y Sadiku, 3.ª ed., sección 12.3, pp. 511–512): corrientes de un Y-Y de tres conductores.

Figura 12.13: fuente en estrella de 110 V eficaces en secuencia abc (Van a 0°), líneas de 5 − j2 Ω y carga en
estrella de 10 + j8 Ω por fase, sin neutro. Balanceado: el equivalente por fase vale aunque no haya neutro, con la
línea y la carga en serie, ZY = 15 + j6 Ω, e Ia = Van/ZY; Ib e Ic, giradas −120° y +120°.

Respuesta del libro: ZY = 16.155∠21.8° Ω; Ia = 6.81∠−21.8° A, Ib = 6.81∠−141.8° A, Ic = 6.81∠98.2° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def terna(va, secuencia='abc'):
    """Las tres tensiones (o corrientes) balanceadas que empiezan en va: (Va, Vb, Vc)."""
    giro = -120.0 if secuencia == 'abc' else 120.0
    return va, va * fasor(1, giro), va * fasor(1, -giro)


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    z_y = (5 - 2j) + (10 + 8j)  # línea más carga, por fase
    ia, ib, ic = (v / z_y for v in terna(fasor(110, 0)))
    return {'ZY [Ω]': z_y, 'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic}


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
