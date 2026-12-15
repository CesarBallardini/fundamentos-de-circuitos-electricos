"""Problema 7.35 (Alexander y Sadiku, 3.ª ed., sección 7.4): dos ecuaciones diferenciales homogéneas.

a) dv/dt + 2v = 0 con v(0) = −1 V; b) 2 di/dt − 3i = 0 con i(0) = 2. La solución de una ecuación homogénea es
x = x(0)e^(st), con s la raíz de la ecuación característica: s = −2 en a) y s = 3/2 en b), que crece sin límite.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0, s_a = -1.0, -2.0  # dv/dt = −2v
    i0, s_b = 2.0, 3.0 / 2.0  # di/dt = (3/2)i
    return {
        'a) v(t) [V]': f'${v0:.4g}e^{{{s_a:.4g}t}}$'.replace('$-1e', '$-e'),
        'b) i(t)': f'${i0:.4g}e^{{{s_b:.4g}t}}$',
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
