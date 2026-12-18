"""Ejemplo 13.7 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): vueltas y corrientes nominales.

Transformador de distribución de 2400/120 V y 9.6 kVA con 50 vueltas en el secundario: n = V2/V1,
N1 = N2/n e I = S/V en cada lado.

Respuesta del libro: n = 0.05, N1 = 1000 vueltas, I1 = 4 A, I2 = 80 A.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2, S, N2 = 2400.0, 120.0, 9600.0, 50
    n = V2 / V1
    return {'n': n, 'N1 [vueltas]': N2 / n, 'I1 [A]': S / V1, 'I2 [A]': S / V2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
