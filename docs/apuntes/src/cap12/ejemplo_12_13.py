"""Ejemplo 12.13 (Alexander y Sadiku, 3.ª ed., sección 12.10, pp. 537–538): tres wattímetros en la carga del 12.9.

Figura 12.36: la carga del ejemplo 12.9 (100 V, secuencia acb, ZA = 15 Ω, ZB = 10 + j5 Ω, ZC = 6 − j8 Ω,
con neutro) y un wattímetro en cada línea con la bobina de tensión al neutro. Cada uno lee Re(VAN·Ia*), etc.; la
suma es la potencia total, la misma que disipan los tres resistores, Σ|I|²R.

Respuesta del libro: P1 = 667 W, P2 = 800 W, P3 = 600 W; PT = 2067 W, igual a Σ|I|²R.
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
    v = terna(fasor(100, 0), 'acb')  # VAN, VBN, VCN
    z = (15, 10 + 5j, 6 - 8j)
    corrientes = [vf / zf for vf, zf in zip(v, z, strict=True)]
    w1, w2, w3 = ((vf * i.conjugate()).real for vf, i in zip(v, corrientes, strict=True))
    return {
        'W1 [W]': w1,
        'W2 [W]': w2,
        'W3 [W]': w3,
        'PT [W]': w1 + w2 + w3,
        'PT por resistores [W]': sum(abs(i) ** 2 * complex(zf).real for i, zf in zip(corrientes, z, strict=True)),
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
