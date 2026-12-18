"""Ejemplo 12.5 (Alexander y Sadiku, 3.ª ed., sección 12.6, p. 519): corrientes de línea de un Δ-Y.

Fuente en delta de 210 V con Vab de referencia (secuencia abc) y carga en estrella de 40 + j25 Ω por fase,
sin impedancia de línea. La fuente se reemplaza por su estrella equivalente, Van = Vab/(√3∠30°), e Ia = Van/ZY.

Respuesta del libro: Van = 121.24∠−30° V; Ia = 2.57∠−62° A, Ib = 2.57∠178° A, Ic = 2.57∠58° A (el libro imprime Ib a
−178°, una errata de signo).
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
    van = fasor(210, 0) / fasor(math.sqrt(3), 30)  # estrella equivalente de la fuente en delta
    ia, ib, ic = terna(van / (40 + 25j))
    return {'Van [V]': van, 'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic}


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
