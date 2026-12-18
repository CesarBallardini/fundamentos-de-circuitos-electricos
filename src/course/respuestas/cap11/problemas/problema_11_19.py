"""Problema 11.19 (Alexander y Sadiku, 3.ª ed., sección 11.3): resistencia de carga para la máxima potencia.

Fasores de pico. j1 Ω de a a tierra, 3 Ω de a a b, una fuente de 4∠0° A que entra a b, 6 Ω de b a tierra y
−j2 Ω de b a c; la carga, un resistor R, va entre c y tierra. Sin carga, VTh = Vb = Is·[6 ∥ (3 + j1)] y
ZTh = −j2 + 6 ∥ (3 + j1). Si la carga sólo puede ser resistiva, R = |ZTh| y P = ½|VTh/(ZTh + R)|²R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Is = 4.0  # A, pico
    Zp = 6 * (3 + 1j) / (6 + 3 + 1j)  # 6 Ω ∥ (3 + j1) Ω
    VTh = Is * Zp
    ZTh = -2j + Zp
    R = abs(ZTh)
    return {'ZTh [Ω]': ZTh, 'R [Ω]': R, 'Pmáx [W]': 0.5 * abs(VTh / (ZTh + R)) ** 2 * R}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
