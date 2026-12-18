"""Problema 7.91 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): la rana del experimento de Galvani.

12 V, 50 Ω y una llave alimentan un inductor de 2 H con la rana (resistor R) en paralelo. Con la llave cerrada el
inductor lleva 12/50 A; al abrirse, esa corriente decae en R con τ = L/R y debe valer 10 mA en t = 5 s:
R = (L/5 s)·ln(0.24/0.01). Es un problema de diseño: no lleva netlist.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 12.0 / 50.0
    return {'R [Ω]': 2.0 / 5.0 * math.log(i0 / 10e-3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
