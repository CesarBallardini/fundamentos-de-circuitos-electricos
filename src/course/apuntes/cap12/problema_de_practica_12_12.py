"""Problema de práctica 12.12 (Alexander y Sadiku, 3.ª ed., sección 12.9, p. 534): la corriente dentro de la fuente.

Figura 12.32: fuente en delta con Vab = 220∠−30° V (+ en a), Vbc = 220∠−150° V (+ en b) y Vca = 220∠90° V (+ en c),
unida sin impedancia de línea a una delta desbalanceada: 10 + j10 Ω de A a B, 10 − j10 Ω de B a C, 10 Ω de C a A.
Cada rama tiene su tensión de línea: IAB = Vab/ZAB, IBC = Vbc/ZBC, ICA = Vca/ZCA; IaA = IAB − ICA, IbB = IBC − IAB,
IcC = ICA − IBC. La corriente que circula dentro de la fuente queda fijada, como en el ejemplo 12.12, si las tres
fuentes tienen la misma impedancia interna: Iab + Ibc + Ica = 0, con la LCK Ica = Iab + IaA e Ibc = Iab − IbB, de
donde Iab = (IbB − IaA)/3 (Ica circula de c a a dentro de la fuente).

Respuesta del libro: Ica = 24.68∠−90° A, IcC = 37.25∠83.8° A, IAB = 15.556∠−75° A.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vab, vbc, vca = fasor(220, -30), fasor(220, -150), fasor(220, 90)
    iab_carga, ibc_carga, ica_carga = vab / (10 + 10j), vbc / (10 - 10j), vca / 10
    ia, ib = iab_carga - ica_carga, ibc_carga - iab_carga
    iab_fuente = (ib - ia) / 3
    return {'Ica [A]': iab_fuente + ia, 'IcC [A]': ica_carga - ibc_carga, 'IAB [A]': iab_carga}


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
