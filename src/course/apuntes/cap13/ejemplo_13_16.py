"""Ejemplo 13.16 (Alexander y Sadiku, 3.ª ed., sección 13.9, p. 594): acoplar un altavoz a un amplificador.

Amplificador con ZTh = 192 Ω y altavoz de 12 Ω. Máxima potencia: ZL/n² = ZTh, n² = 12/192. La potencia en
el altavoz, por cada volt de VTh (eficaz): sin transformador, (1/(192 + 12))²·12; con él, 1/(4·192).

Respuesta del libro: n = 0.25; 288 µW sin transformador y 1302 µW con él (por V² de VTh).
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    ZTh, ZL, VTh = 192.0, 12.0, 1.0
    n = math.sqrt(ZL / ZTh)
    return {
        'n': n,
        'P sin transformador [µW]': (VTh / (ZTh + ZL)) ** 2 * ZL * 1e6,
        'P con transformador [µW]': (VTh / (ZTh + ZL / n**2)) ** 2 * ZL / n**2 * 1e6,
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
