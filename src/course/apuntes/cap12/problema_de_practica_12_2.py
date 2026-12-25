"""Problema de práctica 12.2 (Alexander y Sadiku, 3.ª ed., sección 12.3, p. 512): un Y-Y con tres impedancias por fase.

Generador en estrella con 0.4 + j0.3 Ω por fase, línea de 0.6 + j0.7 Ω y carga en estrella de 24 + j19 Ω, secuencia
abc, Van = 120∠30° V. Las tensiones de línea de la fuente son Vab = Van − Vbn = √3·Van∠30°, y las demás giradas
−120° y 120°. Equivalente por fase: ZY = Zs + Zℓ + ZL = 25 + j20 Ω, Ia = Van/ZY.

Respuesta del libro: a) 207.85∠60°, 207.85∠−60°, 207.85∠−180° V; b) 3.75∠−8.66°, 3.75∠−128.66°, 3.75∠−111.34° A
(errata: la tercera es 3.75∠111.34° A).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    a = fasor(1, 120)
    van = fasor(120, 30)
    zs, zl, zc = 0.4 + 0.3j, 0.6 + 0.7j, 24 + 19j
    vab = van * (1 - a**2)  # Van − Vbn
    ia = van / (zs + zl + zc)
    va_bornes = van - ia * zs
    return {
        'Vab [V]': vab,
        'Vbc [V]': vab * a**2,
        'Vca [V]': vab * a,
        'Ia [A]': ia,
        'Ib [A]': ia * a**2,
        'Ic [A]': ia * a,
        'Vab en los bornes del generador [V]': va_bornes * (1 - a**2),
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
