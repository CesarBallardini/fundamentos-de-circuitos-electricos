"""Problema 6.46 (Alexander y Sadiku, 3.ª ed., sección 6.4): energía en cd de un capacitor y un inductor.

Figura 6.69: una fuente de 3 A entra al nodo 1, del que bajan 4 Ω; de 1 a x, 2 Ω; de x a y, el capacitor de 2 F
(vC, + en x); de y baja 5 Ω; de x baja el inductor de 0.5 H (iL hacia abajo). En cd el inductor es un corto (x a
0 V) y el capacitor un abierto (sin corriente en el de 5 Ω, y = 0 V): vC = 0 e iL es la parte de los 3 A que va
por 2 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    iL = 3.0 * 4 / (4 + 2)  # A, divisor de corriente
    vC = 0.0  # V, x e y quedan a 0 V
    return {'vC [V]': vC, 'iL [A]': iL, 'wC [J]': 0.5 * 2 * vC**2, 'wL [J]': 0.5 * 0.5 * iL**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
