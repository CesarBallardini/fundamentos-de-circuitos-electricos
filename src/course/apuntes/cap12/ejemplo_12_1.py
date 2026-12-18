"""Ejemplo 12.1 (Alexander y Sadiku, 3.ª ed., sección 12.2, p. 508): secuencia de fases de un conjunto de tensiones.

van = 200 cos(ωt + 10°), vbn = 200 cos(ωt − 230°) y vcn = 200 cos(ωt − 110°). Se mide cuánto adelanta cada
fasor al siguiente: si Van adelanta 120° a Vcn y Vcn adelanta 120° a Vbn, después de a pasa por su máximo c y la
secuencia es acb.

Respuesta del libro: Van adelanta 120° a Vcn, que adelanta 120° a Vbn: secuencia acb.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    van, vbn, vcn = fasor(200, 10), fasor(200, -230), fasor(200, -110)
    # Ángulo que adelanta un fasor a otro, en (−180°, 180°].
    a_c = math.degrees(cmath.phase(van / vcn))
    c_b = math.degrees(cmath.phase(vcn / vbn))
    secuencia = 'acb' if round(a_c) == 120 and round(c_b) == 120 else 'abc'
    return {'Van adelanta a Vcn [°]': a_c, 'Vcn adelanta a Vbn [°]': c_b, 'secuencia': secuencia}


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
