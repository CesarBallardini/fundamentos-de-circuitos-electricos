"""Problema 4.20 (Alexander y Sadiku, 3.ª ed., sección 4.4): reducción a una sola fuente de tensión.

Figura 4.88: entre el nodo t y tierra, la fuente de 3 A (que entra a t), 10 Ω, y dos ramas de 20 Ω + 12 V y
40 Ω + 16 V (+ arriba). Cada rama de fuente de tensión en serie pasa a fuente de corriente en paralelo (12/20 A,
16/40 A); las tres fuentes de corriente se suman y los tres resistores quedan en paralelo; al final se vuelve a una
fuente de tensión Vs en serie con R.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_total = 3.0 + 12.0 / 20.0 + 16.0 / 40.0  # fuentes de corriente en paralelo
    r = 1.0 / (1.0 / 10.0 + 1.0 / 20.0 + 1.0 / 40.0)  # 10 ∥ 20 ∥ 40
    return {'Vs [V]': i_total * r, 'R [Ω]': r}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
