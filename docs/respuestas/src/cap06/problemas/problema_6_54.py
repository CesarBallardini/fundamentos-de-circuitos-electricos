"""Problema 6.54 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor en cortocircuito.

Figura 6.76 (en H): a–P 4; P–Q 10 con un cable en paralelo (queda en corto); Q–b 6; Q–b 12 (diagonal); P–T 9;
T–b 3. El de 10 H no interviene; entre P y b quedan 6 ∥ 12 ∥ (9 + 3) = 3 H, en serie con 4 H.
"""

import sys


def paralelo(*inductancias):
    """Inductancia equivalente de inductores en paralelo."""
    return 1.0 / sum(1.0 / x for x in inductancias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Leq [H]': 4.0 + paralelo(6.0, 12.0, 9.0 + 3.0)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
