"""Problema 8.31 (Alexander y Sadiku, 3.ª ed., sección 8.5): valores iniciales con una fuente de corriente que entra.

La fuente 2u(t) A entra en el nodo a; de a a la referencia, 0.5 H (tensión vL); de a a b, 40 Ω; de b a la
referencia, 1 F (tensión vC); de b a una fuente de 50 V, 10 Ω.

Antes, sin la fuente de 2 A y en cd: iL = 50/(40 + 10) = 1 A y vC = 50 − 10·1 = 40 V. En 0+, iL y vC no cambian y
la LCK en a, 2 + (vC − va)/40 = iL, da va = vL.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    il0 = 50 / (40 + 10)  # A
    vc0 = 50 - 10 * il0  # V
    vl0 = vc0 + 40 * (2 - il0)  # V: LCK en a con iL y vC continuos
    return {'vL(0+) [V]': vl0, 'vC(0+) [V]': vc0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
