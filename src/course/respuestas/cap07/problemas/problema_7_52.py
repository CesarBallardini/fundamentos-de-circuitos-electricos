"""Problema 7.52 (Alexander y Sadiku, 3.ª ed., sección 7.6): una llave que no cambia la corriente del inductor.

20 V y 10 Ω llegan al nodo a; de a a tierra, una llave en serie con 40 Ω (se cierra en t = 0) y el inductor de
5 H (i). El inductor es un cortocircuito en cd antes y después: la rama de 40 Ω queda en paralelo con un corto y
no cambia nada, i(0) = i(∞) = 20/10 A. La constante de tiempo existe, L/(10 ∥ 40), pero no hay transitorio.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i = 20.0 / 10.0  # inductor en cortocircuito, antes y después
    return {'i, t < 0 [A]': i, 'i(t), t > 0 [A]': i, 'τ [s]': 5.0 / par(10.0, 40.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
