"""Problema 9.31 (Alexander y Sadiku, 3.ª ed., sección 9.4): un RLC serie.

R = 80 Ω, L = 240 mH y C = 5 mF en serie, alimentados con v = 10 cos 2t V:
Z = R + jωL + 1/(jωC) = 80 + j0.48 − j100 Ω e I = V/Z.
"""

import cmath
import math
import sys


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
    omega = 2.0
    Z = 80 + 1j * omega * 240e-3 + 1 / (1j * omega * 5e-3)
    I_fasor = 10 / Z
    return {'Z [Ω]': Z, 'I [A]': I_fasor, 'i(t) [A]': senoide(I_fasor, omega)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular y debajo en forma polar."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):
            # Una parte menor que 1e-9 del módulo es un residuo de redondeo: vale 0 (y −0 pasa a 0).
            tolerancia = 1e-9 * abs(valor)
            z = complex(
                0.0 if abs(valor.real) < tolerancia else valor.real,
                0.0 if abs(valor.imag) < tolerancia else valor.imag,
            )
            print(f'{nombre} = {z:.6g} {unidad}'.rstrip())
            print(f'{nombre} = {abs(z):.6g}∠{math.degrees(cmath.phase(z)):.6g}° {unidad}'.rstrip())
        else:
            texto = valor if isinstance(valor, str) else f'{valor:.6g}'
            print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
