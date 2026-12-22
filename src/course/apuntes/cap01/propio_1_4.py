"""Ejemplo propio 1.4 (apuntes del capítulo 1, sección 1.6): una fuente que absorbe potencia.

Cuatro elementos entre los nodos a y b, todos con vab = 10 V: una fuente de corriente de 6 A que sale por a, un
resistor por el que entra ix = 4 A por a, una fuente de corriente controlada 0.5·ix que sale por a y una fuente de
tensión de 10 V con el + en a. Las tres primeras potencias salen de la convención pasiva; la cuarta, del balance de
potencia (1.8), y la corriente de la fuente de tensión, de p4 = 10·i4.

Resultado de los apuntes: p1 = −60 W, p2 = 40 W, p3 = −20 W, p4 = 40 W, i4 = 4 A (entra por el +).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    vab, ix = 10.0, 4.0  # V, A
    p1 = -vab * 6.0  # los 6 A salen por el +
    p2 = vab * ix  # ix entra por el +
    p3 = -vab * 0.5 * ix  # 0.5·ix sale por el +
    p4 = -(p1 + p2 + p3)  # balance de potencia
    return {'p1 [W]': p1, 'p2 [W]': p2, 'p3 [W]': p3, 'p4 [W]': p4, 'i4 [A]': p4 / vab}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
