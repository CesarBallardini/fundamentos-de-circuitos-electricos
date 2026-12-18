"""Ejemplo 4.17 (Alexander y Sadiku, 3.ª ed., sección 4.10, p. 158): resistencia desconocida con el puente equilibrado.

Puente de Wheatstone de la figura 4.63 con R1 = 500 Ω y R3 = 200 Ω, equilibrado con R2 = 125 Ω. Sin corriente
por el galvanómetro, los dos divisores dan la misma tensión, R2/(R1 + R2) = Rx/(R3 + Rx), es decir Rx = R3·R2/R1.

Respuesta del libro: Rx = 50 Ω.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    R1, R2, R3 = 500.0, 125.0, 200.0
    Rx = R3 / R1 * R2  # ecuación (4.30)
    return {'Rx [Ω]': Rx, 'v1/v = v2/v': R2 / (R1 + R2)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
