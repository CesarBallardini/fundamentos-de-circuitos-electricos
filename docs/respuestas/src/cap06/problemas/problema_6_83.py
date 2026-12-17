"""Problema 6.83 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): un banco de capacitores de 600 V.

Banco de 40 µF y 600 V con capacitores de 10 µF y 300 V. Dos en serie soportan 600 V (300 V cada uno) y valen
5 µF; se necesitan 40/5 ramas de esas en paralelo.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    por_rama = round(600 / 300)  # capacitores en serie en cada rama
    rama = 10.0 / por_rama  # µF
    ramas = round(40 / rama)
    return {
        'capacitores': por_rama * ramas,
        'C banco [µF]': ramas * rama,
        'conexión': f'{ramas} ramas en paralelo, cada una con {por_rama} capacitores en serie',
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
