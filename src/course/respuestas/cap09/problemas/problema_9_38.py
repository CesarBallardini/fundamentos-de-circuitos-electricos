"""Problema 9.38 (Alexander y Sadiku, 3.ª ed., sección 9.5): dos circuitos con una fuente cada uno.

a) Fuente 10 cos(3t + 45°) A sobre 4 Ω ∥ 1/6 F: V = Is·(4 ∥ −j2) e i = V/4 por el resistor.
b) Fuente 50 cos 4t V con dos ramas, 4 Ω + 1/12 F (corriente i) y 8 Ω + 3 H (tensión v del inductor): cada rama ve
toda la fuente, i = 50/(4 − j3) y v por divisor de tensión.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


def par(*impedancias):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / z for z in impedancias)


def senoide(fasor, omega=None):
    r"""La senoide Re{fasor·e^(jωt)} en KaTeX, con 4 cifras: «$15.62\cos(50t - 9.806^\circ)$».

    omega=None deja la pulsación como ωt; una amplitud de 1 no se escribe.
    """
    fase = math.degrees(cmath.phase(fasor))
    if fase <= -180.0 + 1e-9:
        fase = 180.0  # el ángulo va en (−180°, 180°]
    if omega is None:
        argumento = r'\omega t'
    elif omega == 1:
        argumento = 't'
    elif omega >= 1e4 and math.log10(omega).is_integer():
        argumento = f'10^{{{int(math.log10(omega))}}}t'
    else:
        argumento = f'{omega:.4g}t'
    fase = round(fase, 10)
    if abs(fase) >= 1e-9:
        argumento += f' {"-" if fase < 0 else "+"} {abs(fase):.4g}^\\circ'
    amplitud = f'{abs(fasor):.4g}'
    return f'${"" if amplitud == "1" else amplitud}\\cos({argumento})$'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    wa, wb = 3.0, 4.0
    Va = fasor(10, 45) * par(4, 1 / (1j * wa / 6))
    Ib = 50 / (4 + 1 / (1j * wb / 12))
    Vb = 50 * (1j * wb * 3) / (8 + 1j * wb * 3)
    return {
        'a) i(t) [A]': senoide(Va / 4, wa),
        'a) v(t) [V]': senoide(Va, wa),
        'b) i(t) [A]': senoide(Ib, wb),
        'b) v(t) [V]': senoide(Vb, wb),
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
