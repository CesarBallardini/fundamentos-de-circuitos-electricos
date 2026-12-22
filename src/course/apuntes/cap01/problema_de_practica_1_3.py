"""Problema de práctica 1.3 (Alexander y Sadiku, 3.ª ed., sección 1.3, p. 9): la carga de una corriente por tramos.

Por un elemento circulan 2 A constantes entre 0 y 1 s, y 2t² A después de 1 s. La carga que entra entre 0 y 2 s es
la integral de la corriente, partida en los dos tramos: 2·1 C más la integral de 2t² entre 1 y 2 s, que vale
(2/3)(2³ − 1³) C.

Respuesta del libro: Q = 6.667 C.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    q1 = 2.0 * (1.0 - 0.0)  # tramo constante, C

    def primitiva(t):
        return 2 * t**3 / 3  # ∫ 2t² dt

    q2 = primitiva(2.0) - primitiva(1.0)  # tramo cuadrático, C
    return {'Q [C]': q1 + q2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
