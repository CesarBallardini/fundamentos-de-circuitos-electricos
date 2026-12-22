"""Problema de práctica 2.11 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 50): conductancia equivalente.

Figura 2.41, con conductancias: 8 S y 4 S del terminal superior a un nodo intermedio M (un conductor horizontal une
sus extremos inferiores); 2 S de M al terminal inferior; 6 S de M a un nodo R, y 12 S de R al terminal inferior.
Conductancias en paralelo se suman; en serie se combinan como G1·G2/(G1 + G2).

Respuesta del libro: Geq = 4 S.
"""

import sys


def serie(g1, g2):
    """Conductancia equivalente de dos conductancias en serie."""
    return g1 * g2 / (g1 + g2)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    g_arriba = 8 + 4  # en paralelo, del terminal superior a M
    g_abajo = 2 + serie(6, 12)  # de M al terminal inferior
    return {'Geq [S]': serie(g_arriba, g_abajo)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
