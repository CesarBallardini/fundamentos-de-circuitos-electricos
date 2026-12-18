"""Problema 10.90 (Alexander y Sadiku, 3.ª ed., sección 10.9): el puente de Wien.

Figura 10.132: puente de Wien: un brazo con R y C en serie sobre R ∥ C (tensión VL) y otro con R1 sobre R2; la
salida se toma entre los puntos medios.

VL/Vi = Zp/(Zs + Zp) = 1/[3 + j(ωRC − 1/ωRC)], real (desfase cero) cuando ωRC = 1, es decir en
f0 = 1/(2πRC); allí vale 1/3, y se requiere una ganancia 3 para compensarlo. El programa escribe las
expresiones como texto y calcula VL/Vi en f0 con R = 1 kΩ y C = 1 µF.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C = 1e3, 1e-6
    w0 = 1 / (R * C)  # ω0·RC = 1
    Zs = R + 1 / (1j * w0 * C)
    Zp = 1 / (1 / R + 1j * w0 * C)
    VL = (Zp / (Zs + Zp)).real  # en f0 la parte imaginaria se anula
    return {
        'VL/Vi': r'$\dfrac{1}{3+j(\omega RC-1/\omega RC)}$',
        'f0': r'$\dfrac{1}{2\pi RC}$',
        'VL/Vi en f0': VL,
        'Av': 1 / VL,
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
