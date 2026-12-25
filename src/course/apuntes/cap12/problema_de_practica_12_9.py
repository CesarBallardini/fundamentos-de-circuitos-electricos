"""Problema de práctica 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 526): una delta desbalanceada.

Figura 12.24: 10 − j5 Ω de A a B, 16 Ω de B a C, 8 + j6 Ω de C a A, con tensiones de línea balanceadas de 200 V,
secuencia abc, Vab de referencia. Cada rama tiene su tensión de línea: IAB = Vab/ZAB, IBC = Vbc/ZBC, ICA = Vca/ZCA;
la LCK en los vértices da Ia = IAB − ICA, Ib = IBC − IAB, Ic = ICA − IBC.

Respuesta del libro: 18.05∠−41.06°, 29.15∠−139.8°, 31.87∠74.27° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def corrientes():
    """Tensiones de línea y corrientes de fase y de línea de la delta de la figura 12.24 (Vab de referencia)."""
    a = fasor(1, 120)
    vab = fasor(200, 0)
    vbc, vca = vab * a**2, vab * a
    iab, ibc, ica = vab / (10 - 5j), vbc / 16, vca / (8 + 6j)
    return (vab, vbc, vca), (iab, ibc, ica), (iab - ica, ibc - iab, ica - ibc)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    v, ip, il = corrientes()
    s = sum(vk * ik.conjugate() for vk, ik in zip(v, ip, strict=True))
    return {
        'IAB [A]': ip[0],
        'IBC [A]': ip[1],
        'ICA [A]': ip[2],
        'Ia [A]': il[0],
        'Ib [A]': il[1],
        'Ic [A]': il[2],
        'S carga [VA]': s,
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
