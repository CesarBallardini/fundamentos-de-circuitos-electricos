"""Problema 9.24 (Alexander y Sadiku, 3.ª ed., sección 9.3): dos ecuaciones integrodiferenciales.

a) v + ∫v dt = 10 cos t; b) dv/dt + 5v + 4∫v dt = 20 sen(4t + 10°). Con fasores, d/dt → jω y ∫ dt → 1/(jω):
V·(coeficientes) = fuente, y se despeja V (respuesta de estado estable).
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
    Va = 10 / (1 + 1 / 1j)  # ω = 1
    Vb = fasor(20, 10 - 90) / (1j * 4 + 5 + 4 / (1j * 4))  # ω = 4
    return {'a) v(t) [V]': senoide(Va, 1), 'b) v(t) [V]': senoide(Vb, 4)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
