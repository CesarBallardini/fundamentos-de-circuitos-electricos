"""Problema 3.30 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): dos fuentes controladas y cruces sin conexión.

Figura 3.79, leída con los cruces de los dos conductores verticales sin conexión: 100 V (+ en S) y 10 Ω hasta n1;
20 Ω de n1 a D; fuente controlada 4vo (+ en D). Un conductor vertical une tierra con el 40 Ω, por el que sube Io; el
40 Ω sigue hasta P y la fuente de 120 V (− en P) vuelve a tierra por el otro conductor. La fuente controlada 2Io
entra al nodo vo, que tiene 80 Ω a tierra. LTK en el lazo del 40 Ω y la fuente de 120 V: Io = 120/40; LCK en vo:
vo = 80 · 2Io.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 120 / 40  # LTK en el lazo del 40 Ω y la fuente de 120 V
    vo = 80 * 2 * Io  # LCK en vo
    return {
        'vo [V]': vo,
        'Io [A]': Io,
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
