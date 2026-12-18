"""Ejemplo 12.4 (Alexander y Sadiku, 3.ª ed., sección 12.5, pp. 515–516): corrientes de fase y de línea de un Δ-Δ.

Generador en delta con Vab = 330∠0° V en secuencia abc y carga en delta de 20 − j15 Ω por fase, sin
impedancia de línea. Cada rama de la carga está en paralelo con una fuente: IAB = Vab/ZΔ; las corrientes de línea
se obtienen de la LCK en los vértices (Ia = IAB − ICA, √3 veces mayor y atrasada 30°).

Respuesta del libro: IAB = 13.2∠36.87°, IBC = 13.2∠−83.13°, ICA = 13.2∠156.87° A; Ia = 22.86∠6.87°, Ib =
22.86∠−113.13°, Ic = 22.86∠126.87° A.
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
    z_d = 20 - 15j
    iab, ibc, ica = terna(fasor(330, 0) / z_d)
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'Ia [A]': iab - ica,
        'Ib [A]': ibc - iab,
        'Ic [A]': ica - ibc,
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
