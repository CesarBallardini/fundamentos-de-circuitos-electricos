"""Problema 7.77 (Alexander y Sadiku, 3.ª ed., sección 7.8): capacitor entre dos partes del circuito.

5 A y 4 Ω están unidos por una llave, que se abre en t = 0, al nodo b (6 Ω a tierra); 100 mF van de b a c (v); en
c, 20 Ω a tierra y 5 Ω hasta una fuente de 30 V. Antes: b está a 5 A·(4 ∥ 6) Ω y c a 30·20/25 V. Después, b
queda sólo con 6 Ω: v(∞) = 0 − 30·20/25 V, y el capacitor ve 6 + 20 ∥ 5 Ω.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vc = 30.0 * 20.0 / 25.0  # nodo c, antes y después
    v0 = 5.0 * par(4.0, 6.0) - vc
    v_inf = 0.0 - vc
    tau = (6.0 + par(20.0, 5.0)) * 0.1
    texto = f'${v_inf:.4g} + {v0 - v_inf:.4g}e^{{-{1 / tau:.4g}t}}$'.replace('e^{-1t}', 'e^{-t}')
    return {'τ [s]': tau, 'v(0+) [V]': v0, 'v(∞) [V]': v_inf, 'v(t) [V]': texto}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
