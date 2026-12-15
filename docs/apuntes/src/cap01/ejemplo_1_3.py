"""Ejemplo 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 9): de la corriente a la carga.

Por un terminal circula i = 3t² − t A. La carga que entra entre 1 s y 2 s es la integral de la corriente en ese
intervalo; con la primitiva F(t) = t³ − t²/2, Q = F(2) − F(1).

Respuesta del libro: Q = 5.5 C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""

    def primitiva(t):
        return t**3 - t**2 / 2  # ∫ (3t² − t) dt

    return {'Q [C]': primitiva(2.0) - primitiva(1.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
