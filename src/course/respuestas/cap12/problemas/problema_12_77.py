"""Problema 12.77 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pérdidas en un generador.

Un generador entrega 3.6 kVA con fp 0.85 en atraso; la carga recibe 2.5 kW y cada línea pierde 80 W. La
potencia activa del generador es 3.6·0.85 = 3.06 kW; lo que no llega a la carga ni se pierde en las líneas se
atribuye al generador.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    p_gen = 3600 * 0.85
    return {'P generador [W]': p_gen, 'pérdidas generador [W]': p_gen - 2500 - 3 * 80}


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
