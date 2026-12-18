"""Ejemplo 13.17 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 596): un transformador de distribución para un hogar.

Figura 13.68: transformador de 2400/240 V con 72 vueltas en el secundario, con toma central; carga de ocho
focos de 100 W y un televisor de 350 W (a 120 V) y una cocina de 15 kW (a 240 V), todas resistivas.
Np = Ns·Vp/Vs; Ip = S/Vp.

Respuesta del libro: Np = 720 vueltas, Ip = 6.729 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vp, Vs, Ns = 2400.0, 240.0, 72
    S = 8 * 100 + 350 + 15000  # W, cargas resistivas
    return {'Np [vueltas]': Ns * Vp / Vs, 'Ip [A]': S / Vp}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
