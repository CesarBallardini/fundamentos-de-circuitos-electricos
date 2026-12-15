"""Problema 7.80 (Alexander y Sadiku, 3.ª ed., sección 7.8): una llave que divide el circuito en dos mitades.

30 V y 10 Ω llegan al nodo izquierdo, con 5 Ω (i1) a tierra, unido por la posición a de la llave al nodo
derecho, con 6 Ω (i2) y 4 H (iL, tensión vo) a tierra; la posición b lleva a 3 Ω. La llave pasa de a a b en
t = 0. Antes, el inductor pone en cortocircuito 5 Ω y 6 Ω y toma 30/10 A: i1 = i2 = vo = 0. Después, la mitad
izquierda queda sola (30 V en 10 + 5 Ω) y el inductor se descarga en 6 ∥ 3 Ω: vo(0+) = −(6 ∥ 3)·iL(0),
i2 = vo/6.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    iL0 = 30.0 / 10.0  # el inductor pone en cortocircuito 5 Ω y 6 Ω
    i1_despues = 30.0 / (10.0 + 5.0)
    R = par(6.0, 3.0)
    vo0 = -R * iL0
    tau = 4.0 / R
    return {
        'a) i1(0−) [A]': 0.0,
        'a) i2(0−) [A]': 0.0,
        'a) vo(0−) [V]': 0.0,
        'a) i1(0+) [A]': i1_despues,
        'a) i2(0+) [A]': vo0 / 6.0,
        'a) vo(0+) [V]': vo0,
        'b) τ [s]': tau,
        'b) iL(t) [A]': f'${iL0:.4g}e^{{-t/{tau:.4g}}}$',
        'c) i1(∞) [A]': i1_despues,
        'c) i2(∞) [A]': 0.0,
        'c) vo(∞) [V]': 0.0,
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
