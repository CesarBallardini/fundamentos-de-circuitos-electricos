"""Problema 9.6 (Alexander y Sadiku, 3.ª ed., sección 9.2): cuál se adelanta en tres pares de senoides.

a) v = 10 cos(4t − 60°) e i = 4 sen(4t + 50°) = 4 cos(4t − 40°); b) v1 = 4 cos(377t + 10°) y
v2 = −20 cos 377t = 20 cos(377t + 180°); c) x = 13 cos 2t + 5 sen 2t, de fasor 13 − j5, e y = 15 cos(2t − 11.8°).
El ángulo del cociente de los fasores, en (−180°, 180°], es el adelanto del primero sobre el segundo; en b) son
170°, el desfase menor que 180° (lo mismo que un atraso de 190°).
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


def adelanto(nombre1, x1, nombre2, x2):
    """Relación y desfase en grados entre dos senoides por sus fasores: el ángulo de x1/x2, en (−180°, 180°]."""
    angulo = math.degrees(cmath.phase(x1 / x2))
    if angulo > 0:
        return f'{nombre1} se adelanta a {nombre2}', angulo
    return f'{nombre1} se atrasa de {nombre2}', -angulo


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    a = adelanto('i', fasor(4, 50 - 90), 'v', fasor(10, -60))
    b = adelanto('v2', complex(-20), 'v1', fasor(4, 10))
    X = 13 - 5j  # 13 cos 2t + 5 sen 2t
    c = adelanto('y', fasor(15, -11.8), 'x', X)
    return {
        'a) relación': a[0],
        'a) desfase [°]': a[1],
        'b) relación': b[0],
        'b) desfase [°]': b[1],
        'c) x(t)': senoide(X, 2),
        'c) relación': c[0],
        'c) desfase [°]': c[1],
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
