"""Problema 8.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): ecuación con un diodo túnel.

vs, R y L (corriente i) llegan al nodo v; de v a la referencia, C y un diodo túnel cuya corriente es iD = f(v).

LTK en el lazo de la fuente: L·di/dt + R·i + v = vs. LCK en v: i = C·dv/dt + iD, así que
di/dt = C·d²v/dt² + diD/dt. Reemplazando se elimina i; con iD = f(v), diD/dt = f'(v)·dv/dt. La respuesta es
simbólica.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    # Respuesta simbólica: se reemplaza i = C·dv/dt + iD en la LTK.
    return {
        'ecuación': '$LC\\frac{d^2v}{dt^2} + RC\\frac{dv}{dt} + L\\frac{di_D}{dt} + Ri_D + v = v_s$',
        'con iD = f(v)': "$LC\\frac{d^2v}{dt^2} + \\left(RC + Lf'(v)\\right)\\frac{dv}{dt} + Rf(v) + v = v_s$",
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
