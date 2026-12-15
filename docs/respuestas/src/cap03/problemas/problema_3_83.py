"""Problema 3.83 (Alexander y Sadiku, 3.ª ed., sección 3.8): red dada por su lista de elementos.

La red de la netlist del enunciado: 20 Ω (1–2), 50 Ω (2–0), 70 Ω (2–3), 30 Ω (3–0), 20 V del nodo 1 a tierra y una
fuente de 2 A que saca corriente del nodo 2 hacia tierra. LCK en el nodo 2, con la serie 70 Ω + 30 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v2 = (20 / 20 - 2) / (1 / 20 + 1 / 50 + 1 / (70 + 30))  # LCK en el nodo 2
    return {
        'red': (
            'fuente de 20 V en el nodo 1; 20 Ω de 1 a 2; del nodo 2 a tierra: 50 Ω, la serie 70 Ω–30 Ω (por el '
            'nodo 3) y la fuente de 2 A'
        ),
        'v2 [V]': v2,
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
