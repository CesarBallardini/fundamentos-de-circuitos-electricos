"""Problema 16.60 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): pasabanda de realimentación múltiple.

La fuente vi llega por C1 al nodo a; de a salen R hacia la salida y R hacia la entrada inversora, y C2 va de la
entrada inversora a la salida; la no inversora está a tierra. R = 10 kΩ, C2 = 1 µF y C1 = 0.5 µF (la figura
rotula «0.5 ΩF»). Con la tierra virtual, Va = −sR·C2·Vo, y el nodo a da

    Vo/Vi = −(s/(RC2))/(s² + 2s/(RC1) + 1/(R²C1C2)) = a·s/(s² + b·s + c)
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, C1, C2 = 10e3, 0.5e-6, 1e-6
    a = -1.0 / (R * C2)
    b = 2.0 / (R * C1)
    c = 1.0 / (R**2 * C1 * C2)
    return {
        'a [1/s]': a,
        'b [1/s]': b,
        'c [1/s²]': c,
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
