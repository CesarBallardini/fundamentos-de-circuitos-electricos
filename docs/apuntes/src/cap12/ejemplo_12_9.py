"""Ejemplo 12.9 (Alexander y Sadiku, 3.ª ed., sección 12.8, p. 526): estrella desbalanceada con neutro.

Figura 12.23: tensiones balanceadas de 100 V en secuencia acb (VAN = 100∠0°, VBN = 100∠120°,
VCN = 100∠−120° V), ZA = 15 Ω, ZB = 10 + j5 Ω, ZC = 6 − j8 Ω y conductor de neutro. Con el neutro, cada fase es
independiente: Ia = VAN/ZA, etc.; In = −(Ia + Ib + Ic) llega a N por el neutro.

Respuesta del libro: Ia = 6.67∠0°, Ib = 8.94∠93.44°, Ic = 10∠−66.87° A; In = 10.06∠178.4° A.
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
    ia, ib, ic = (vf / zf for vf, zf in zip(v, (15, 10 + 5j, 6 - 8j), strict=True))
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'In [A]': -(ia + ib + ic)}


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
