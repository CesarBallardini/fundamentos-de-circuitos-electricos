"""Problema 9.23 (Alexander y Sadiku, 3.ª ed., sección 9.3): dos sumas de senoides.

a) 50 cos(ωt + 30°) + 30 cos(ωt − 90°) V; b) 15 cos(ωt + 45°) − 10 sen(ωt + 45°) A, donde sen(ωt + 45°)
tiene fasor 1∠−45°. Suma de fasores; la pulsación genérica queda como ωt.
"""

import cmath
import math
import sys


def fasor(modulo, angulo_grados):
    """El complejo de módulo y ángulo (en grados) dados."""
    return cmath.rect(modulo, math.radians(angulo_grados))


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
    return {
        'a) v [V]': senoide(fasor(50, 30) + fasor(30, -90)),
        'b) i [A]': senoide(fasor(15, 45) - fasor(10, 45 - 90)),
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
