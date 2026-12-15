"""Problema 3.84 (Alexander y Sadiku, 3.ª ed., sección 3.9): un modelo de transistor con dos fuentes controladas.

Figura 3.121: fuente de 3 mV y 4 kΩ hasta el nodo X (Io de X hacia la fuente); fuente controlada vo/100 (+ en X); a
la salida, 50Io que entra al nodo vo y 20 kΩ a tierra. Salida: vo = 50Io · 20k = 10⁶ Io; entrada:
Io = (vo/100 − 3 mV)/4k; se despeja Io.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 3e-3 / (1e6 / 100 - 4e3)  # A; de Io = (10⁶ Io/100 − 3 mV)/4k
    vo = 50 * Io * 20e3
    return {
        'vo [V]': vo,
        'Io [μA]': Io * 1e6,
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
