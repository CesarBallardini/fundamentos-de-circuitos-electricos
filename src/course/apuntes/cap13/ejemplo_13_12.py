"""Ejemplo 13.12 (Alexander y Sadiku, 3.ª ed., sección 13.7, p. 585): un banco trifásico Y-Δ para una carga de 42 kVA.

Figura 13.50: tres transformadores 1:5 con los primarios en estrella (neutro a tierra) y los secundarios en
delta alimentan una carga equilibrada de 42 kVA con 240 V de línea. Con (13.69a) y (13.71): ILs = S/(√3·VLs),
ILp = n·ILs/√3 y VLp = √3·VLs/n; cada unidad lleva S/3.

Respuesta del libro: conexión Y-Δ; ILs = 101 A, ILp = 292 A, VLp = 83.14 V; 14 kVA por transformador.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n, S, VLs = 5, 42e3, 240.0
    ILs = S / (math.sqrt(3) * VLs)
    return {
        'conexión': 'Y-Δ',  # primarios en estrella, secundarios en delta
        'ILs [A]': ILs,
        'ILp [A]': n * ILs / math.sqrt(3),
        'VLp [V]': math.sqrt(3) * VLs / n,
        'S por transformador [kVA]': S / 3 / 1e3,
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
