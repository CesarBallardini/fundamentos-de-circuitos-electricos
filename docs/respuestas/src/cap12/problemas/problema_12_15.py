"""Problema 12.15 (Alexander y Sadiku, 3.ª ed., sección 12.4): delta y estrella en paralelo con líneas de 1 + j1 Ω.

Fuente de 210 V de línea (abc) con líneas de 1 + j1 Ω, una delta de 24 − j30 Ω y una estrella de 12 + j5 Ω.
La delta pasa a estrella (8 − j10 Ω) y queda en paralelo con la otra; por fase, Z = Zl + (ZΔ/3 ∥ ZY) e
Ia = (210/√3)/Z, con Van de referencia.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    z = (1 + 1j) + par((24 - 30j) / 3, 12 + 5j)
    ia = fasor(210 / math.sqrt(3), 0) / z
    return {'IL [A]': abs(ia), 'Ia [A]': ia}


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
