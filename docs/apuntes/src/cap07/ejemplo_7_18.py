"""Ejemplo 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.8, pp. 290–292): dos interruptores en t = 0.

Figura 7.67: en t = 0 un interruptor conecta a la izquierda del capacitor de 0.1 F (v, + a la izquierda) la fuente
de 30 V con su divisor de 12 Ω y 6 Ω, y otro desconecta, a la derecha, la fuente de 4 A con 3 Ω; a cada lado del
capacitor hay además 6 Ω a tierra. Antes: izquierda a 0 V y derecha a 4 A·(6 ∥ 3) Ω, v(0) = −8 V. Después: el
Thevenin de la izquierda (30·6/18 V, 12 ∥ 6 Ω) en serie con los 6 Ω de la derecha.

Respuesta del libro: v(t) = 10 − 18e^(−t) V para t > 0.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 0.1  # F
    v0 = 0.0 - 4.0 * par(6.0, 3.0)  # antes: izquierda a 0 V, derecha alimentada por los 4 A
    V_Th = 30.0 * 6.0 / (12.0 + 6.0)
    R_Th = par(12.0, 6.0) + 6.0
    tau = R_Th * C
    texto = f'${V_Th:.4g} - {V_Th - v0:.4g}e^{{-{1 / tau:.4g}t}}$'.replace('e^{-1t}', 'e^{-t}')
    return {'v(0) [V]': v0, 'v(∞) [V]': V_Th, 'τ [s]': tau, 'v(t) [V]': texto}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
