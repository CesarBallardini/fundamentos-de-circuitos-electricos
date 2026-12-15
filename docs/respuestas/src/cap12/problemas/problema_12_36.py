"""Problema 12.36 (Alexander y Sadiku, 3.ª ed., sección 12.7): línea que entrega 1 MVA a 4200 V.

Línea de 4 + j1 Ω por fase que entrega 1 MVA con fp 0.75 en atraso a una carga con 4200 V de línea (la
tensión en la carga). Sc = 1 MVA∠41.41°; por fase, con VAN de referencia, Ia = (Sc/3/VAN)*; la línea pierde
3·|Ia|²·4 Ω; la fuente entrega Sc + 3|Ia|²Zl y su tensión es Van = VAN + Ia(4 + j1).
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El fasor de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vp = fasor(4200 / math.sqrt(3), 0)
    s_carga = 1e6 * fasor(1, math.degrees(math.acos(0.75)))
    ia = (s_carga / 3 / vp).conjugate()
    zl = 4 + 1j
    return {
        'a) S carga [VA]': s_carga,
        'a) S fuente [VA]': s_carga + 3 * abs(ia) ** 2 * zl,
        'b) P línea [W]': 3 * abs(ia) ** 2 * zl.real,
        'c) VL fuente [V]': math.sqrt(3) * abs(vp + ia * zl),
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
