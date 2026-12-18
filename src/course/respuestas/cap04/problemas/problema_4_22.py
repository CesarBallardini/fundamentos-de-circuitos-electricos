"""Problema 4.22 (Alexander y Sadiku, 3.ª ed., sección 4.4): transformaciones a los dos lados.

Figura 4.90: la fuente de 2 A sale del nodo t hacia tierra; 5 Ω de t a tierra; 5 Ω de t a m; 4 Ω de m a tierra
(i hacia abajo); 10 Ω de m a la fuente de 20 V (+ arriba). Izquierda: 2 A ∥ 5 Ω pasa a −10 V en serie con 5 Ω; con
el otro 5 Ω, −10 V con 10 Ω, es decir −1 A ∥ 10 Ω. Derecha: 20 V con 10 Ω pasa a 2 A ∥ 10 Ω. En m quedan 1 A sobre
10 ∥ 10 ∥ 4 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i_izquierda = -2.0 * 5.0 / (5.0 + 5.0)  # −10 V con 10 Ω → −1 A ∥ 10 Ω
    i_derecha = 20.0 / 10.0  # 20 V con 10 Ω → 2 A ∥ 10 Ω
    vm = (i_izquierda + i_derecha) / (1.0 / 10.0 + 1.0 / 10.0 + 1.0 / 4.0)
    return {'i [A]': vm / 4.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
