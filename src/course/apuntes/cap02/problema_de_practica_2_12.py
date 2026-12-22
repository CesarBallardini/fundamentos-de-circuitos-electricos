"""Problema de práctica 2.12 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 51): reducir y volver.

Figura 2.43: fuente de 15 V; del nodo superior a salen un resistor de 12 Ω (v1, i1) y otro de 6 Ω, en paralelo, hasta
el nodo n; de n a la línea inferior, 10 Ω y 40 Ω en paralelo (v2 en el de 40 Ω, i2 bajando por él). Se reducen los
dos paralelos, el divisor de tensión da v1 y v2, y la ley de Ohm las corrientes.

Respuesta del libro: v1 = 5 V, i1 = 416.7 mA, p1 = 2.083 W, v2 = 10 V, i2 = 250 mA, p2 = 2.5 W.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    r_arriba = paralelo(12, 6)
    r_abajo = paralelo(10, 40)
    v2 = 15 * r_abajo / (r_arriba + r_abajo)  # divisor de tensión
    v1 = 15 - v2
    return {
        'v1 [V]': v1,
        'i1 [mA]': v1 / 12 * 1e3,
        'p1 [W]': v1**2 / 12,
        'v2 [V]': v2,
        'i2 [mA]': v2 / 40 * 1e3,
        'p2 [W]': v2**2 / 40,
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
