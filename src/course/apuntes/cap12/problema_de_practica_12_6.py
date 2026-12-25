"""Problema de práctica 12.6 (Alexander y Sadiku, 3.ª ed., sección 12.7, p. 523): potencias del Y-Y del 12.2.

Circuito del problema de práctica 12.2: Ia = 120∠30°/(25 + j20) = 3.748∠−8.66° A. La fuente (las fem) entrega
3·Van·Ia*; como en el ejemplo 12.6, se da como potencia absorbida, con signo menos. La carga absorbe 3|Ia|²·ZL; la
impedancia interna y la línea, 3|Ia|²·Zs y 3|Ia|²·Zℓ. La suma de las cuatro potencias absorbidas es nula.

Respuesta del libro: fuente −(1054 + j843.3) VA, carga 1012 + j801.6 VA (con Ia redondeada a 3.75 A).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    van = fasor(120, 30)
    zs, zl, zc = 0.4 + 0.3j, 0.6 + 0.7j, 24 + 19j
    ia = van / (zs + zl + zc)
    i2 = abs(ia) ** 2
    s_fuente = -3 * van * ia.conjugate()
    s_carga = 3 * i2 * zc
    s_interna = 3 * i2 * zs
    s_linea = 3 * i2 * zl
    return {
        'S fuente [VA]': s_fuente,
        'S carga [VA]': s_carga,
        'S impedancia interna [VA]': s_interna,
        'S línea [VA]': s_linea,
        'suma de potencias absorbidas [VA]': s_fuente + s_carga + s_interna + s_linea,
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
