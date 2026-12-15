"""Problema 12.85 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): calefactor trifásico de 27 kW.

Diseño de un calefactor trifásico resistivo en estrella de 27 kW a 240 V de línea: cada fase disipa 9 kW con
Vp = 240/√3; R = Vp²/P. Es un diseño posible: sirve cualquier arreglo que dé esa resistencia por fase.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vp = 240 / math.sqrt(3)
    r = vp**2 / 9e3
    return {'R por fase [Ω]': r, 'IL [A]': vp / r}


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
