"""Ejemplo 12.3 (Alexander y Sadiku, 3.ª ed., sección 12.4, pp. 513–514): una carga en delta, por los dos caminos.

Fuente en estrella abc con Van = 100∠10° V y carga en delta de 8 + j4 Ω por fase, sin impedancia de línea.
Por la delta: VAB = √3·Van∠30°, IAB = VAB/ZΔ y las corrientes de línea por la LCK en los vértices (Ia = IAB − ICA).
Por fase: con la delta pasada a estrella, Ia = Van/(ZΔ/3).

Respuesta del libro: IAB = 19.36∠13.43°, IBC = 19.36∠−106.57°, ICA = 19.36∠133.43° A; Ia = 33.54∠−16.57°, Ib =
33.53∠−136.57°, Ic = 33.53∠103.43° A.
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
    van = fasor(100, 10)
    z_d = 8 + 4j
    vab = van * fasor(math.sqrt(3), 30)  # tensión de línea: √3·Van adelantada 30°
    iab, ibc, ica = terna(vab / z_d)
    return {
        'IAB [A]': iab,
        'IBC [A]': ibc,
        'ICA [A]': ica,
        'Ia [A]': iab - ica,
        'Ib [A]': ibc - iab,
        'Ic [A]': ica - ibc,
        'Ia por fase [A]': van / (z_d / 3),  # la delta como estrella de ZΔ/3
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
