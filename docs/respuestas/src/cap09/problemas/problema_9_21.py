"""Problema 9.21 (Alexander y Sadiku, 3.ª ed., sección 9.3): dos sumas de senoides y una integral definida.

a) 5 cos(2t + 15°) − 4 sen(2t − 30°); b) 8 sen t + 4 cos(t + 50°); c) la integral de 0 a t de
10 cos 40t + 50 sen 40t. Sumas de fasores (sen x = cos(x − 90°)); integrar es dividir el fasor por jω, y como la
integral parte de 0 se suma la constante que anula h(0): h(t) = −Re(H) + Re(H·e^(j40t)).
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
    a = fasor(5, 15) - fasor(4, -30 - 90)
    b = fasor(8, -90) + fasor(4, 50)
    H = (10 - 50j) / (1j * 40)  # fasor de la integral sin la constante; 50 sen 40t tiene fasor −j50
    return {
        'a) f(t)': senoide(a, 2),
        'b) g(t)': senoide(b, 1),
        'c) h(t)': f'${-H.real:.4g} + ' + senoide(H, 40)[1:],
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
