"""Problema 7.36 (Alexander y Sadiku, 3.ª ed., sección 7.4): dos ecuaciones diferenciales con escalón.

a) dv/dt + v = u(t) con v(0) = 0; b) 2 dv/dt − v = 3u(t) con v(0) = −6. Para t > 0, la solución es la particular
constante más la homogénea, con la constante fijada por v(0): en a) 1 + Ae^(−t), A = −1; en b) −3 + Ae^(t/2),
A = −6 + 3.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vp_a, A_a = 1.0, 0.0 - 1.0  # particular y constante de a)
    vp_b, A_b = -3.0, -6.0 - (-3.0)  # particular y constante de b)
    return {
        'a) v(t)': f'${vp_a:.4g} - {-A_a:.4g}e^{{-t}}$'.replace(' 1e', ' e'),
        'b) v(t)': f'${vp_b:.4g} - {-A_b:.4g}e^{{t/2}}$',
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
