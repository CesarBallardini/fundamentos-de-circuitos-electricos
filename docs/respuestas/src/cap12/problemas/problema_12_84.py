"""Problema 12.84 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): motor, capacitor y focos.

Motor en delta de 4 kVA (fp 0.72 en atraso) a 440 V, un capacitor de 1.8 kvar entre a y b y 800 W de focos
entre c y el neutro. Con Van = 254∠0° V, el motor toma (S/3/Vfase)* en cada fase; el capacitor lleva
(−j1800/Vab)* de a a b; los focos, (800/Vcn)* de c al neutro. In, en el sentido de su flecha (hacia las cargas),
es la corriente de los focos cambiada de signo.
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
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    van, vbn, vcn = terna(fasor(440 / math.sqrt(3), 0))
    s_motor = 4e3 * fasor(1, math.degrees(math.acos(0.72)))
    ia_m, ib_m, ic_m = ((s_motor / 3 / v).conjugate() for v in (van, vbn, vcn))
    i_cap = (-1.8e3j / (van - vbn)).conjugate()  # de a hacia b por el capacitor
    i_luz = (800 / vcn).conjugate()  # de c al neutro por los focos
    return {'Ia [A]': ia_m + i_cap, 'Ib [A]': ib_m - i_cap, 'Ic [A]': ic_m + i_luz, 'In [A]': -i_luz}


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
