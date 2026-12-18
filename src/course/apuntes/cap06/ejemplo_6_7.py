"""Ejemplo 6.7 (Alexander y Sadiku, 3.ª ed., sección 6.3, p. 225): tensiones en una red serie-paralelo de capacitores.

Figura 6.18: una fuente de 30 V alimenta, en serie, capacitores de 20 mF (v1) y 30 mF (v2) y el paralelo de 40 mF
con 20 mF (v3), todos descargados al principio. El paralelo vale 60 mF; los tres bloques en serie llevan la misma
carga q = Ceq·30 V, y cada tensión es q/C.

Respuesta del libro: Ceq = 10 mF, q = 0.3 C, v1 = 15 V, v2 = 10 V y v3 = 5 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C1, C2, C3 = 20e-3, 30e-3, 40e-3 + 20e-3  # F (el tercero es el paralelo)
    Ceq = 1.0 / (1 / C1 + 1 / C2 + 1 / C3)
    q = Ceq * 30.0  # C, la misma en los tres bloques en serie
    return {'Ceq [mF]': Ceq * 1e3, 'q [C]': q, 'v1 [V]': q / C1, 'v2 [V]': q / C2, 'v3 [V]': q / C3}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
