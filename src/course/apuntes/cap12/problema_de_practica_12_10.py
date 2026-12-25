"""Problema de práctica 12.10 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 528): un Δ-Δ desbalanceado.

Figura 12.26: fuente en delta con Vab = 220∠0° V (+ en a), Vbc = 220∠120° V (+ en b) y Vca = 220∠−120° V (+ en c),
secuencia acb; las líneas no tienen impedancia, así que cada rama de la carga tiene una tensión de la fuente:
−j5 Ω de A a B, j10 Ω de B a C y 10 Ω de A a C. Corrientes de rama IAB = Vab/(−j5), IBC = Vbc/(j10),
IAC = Vac/10; de línea, Ia = IAB + IAC, Ib = IBC − IAB, Ic = −IAC − IBC. Sólo la rama de 10 Ω absorbe potencia activa.

Respuesta del libro: 64∠80.1°, 38.1∠−60°, 42.5∠225° A; 4.84 kW.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vab, vbc, vca = fasor(220, 0), fasor(220, 120), fasor(220, -120)
    iab, ibc, iac = vab / -5j, vbc / 10j, -vca / 10
    return {
        'Ia [A]': iab + iac,
        'Ib [A]': ibc - iab,
        'Ic [A]': -iac - ibc,
        'P [W]': abs(iac) ** 2 * 10,
        'S carga [VA]': vab * iab.conjugate() + vbc * ibc.conjugate() - vca * iac.conjugate(),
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
