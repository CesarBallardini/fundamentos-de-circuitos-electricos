"""Problema 12.52 (Alexander y Sadiku, 3.ª ed., sección 12.8): estrella de cuatro hilos con cargas distintas.

Estrella de cuatro hilos con Van = 120∠120°, Vbn = 120∠0° y Vcn = 120∠−120° V, y cargas de 20∠60°, 30∠0°
y 40∠30° Ω. El neutro ideal hace independiente cada fase; In = Ia + Ib + Ic va de N a n por el neutro.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v = (fasor(120, 120), fasor(120, 0), fasor(120, -120))
    ia, ib, ic = (vf / zf for vf, zf in zip(v, (fasor(20, 60), 30, fasor(40, 30)), strict=True))
    return {'Ia [A]': ia, 'Ib [A]': ib, 'Ic [A]': ic, 'In [A]': ia + ib + ic}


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
