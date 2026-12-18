"""Problema 12.73 (Alexander y Sadiku, 3.ª ed., sección 12.10): dos fuentes contra una línea común y una delta.

Dos fuentes de 240 V contra una línea común a tierra alimentan una delta de 10 + j30 Ω: las líneas exteriores
están a Vt = 240∠−60° y Vb = 240∠−120° V respecto de la común. Los wattímetros miden la corriente de cada línea
exterior y su tensión respecto de la común: W = Re(V·I*). Corrientes de línea por la LCK.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = 10 + 30j
    vt, vb = fasor(240, -60), fasor(240, -120)
    it, ib = vt / z + (vt - vb) / z, vb / z + (vb - vt) / z
    w1, w2 = (vt * it.conjugate()).real, (vb * ib.conjugate()).real
    return {'W1 [W]': w1, 'W2 [W]': w2, 'P [W]': w1 + w2}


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
