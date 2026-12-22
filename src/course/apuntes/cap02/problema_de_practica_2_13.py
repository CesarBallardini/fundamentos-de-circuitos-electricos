"""Problema de práctica 2.13 (Alexander y Sadiku, 3.ª ed., sección 2.6, p. 52): divisor de corriente y potencias.

Figura 2.45: una fuente de 10 mA inyecta hacia arriba en el nodo N; de N a la línea inferior bajan 5 kΩ y 20 kΩ
(v2 en el de 20 kΩ), y la rama de 1 kΩ y 3 kΩ en serie (v1 en el de 3 kΩ). La fuente ve los tres caminos en
paralelo; v1 sale del divisor de tensión de la rama serie.

Respuesta del libro: a) v1 = 15 V, v2 = 20 V; b) 75 mW y 20 mW; c) 200 mW.
"""

import sys


def paralelo(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1 / sum(1 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i_s = 10e-3  # A
    v2 = i_s * paralelo(5e3, 20e3, 1e3 + 3e3)
    v1 = v2 * 3e3 / (1e3 + 3e3)  # divisor de tensión de la rama serie
    return {
        'a) v1 [V]': v1,
        'a) v2 [V]': v2,
        'b) p 3 kΩ [mW]': v1**2 / 3e3 * 1e3,
        'b) p 20 kΩ [mW]': v2**2 / 20e3 * 1e3,
        'c) p fuente [mW]': v2 * i_s * 1e3,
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
