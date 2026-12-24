"""Problema de práctica 10.9 (Alexander y Sadiku, 3.ª ed., sección 10.6, p. 429): Thevenin con fuente dependiente.

Figura 10.27 (dada con impedancias): nodo L a la izquierda, unido a la línea inferior (terminal b) por −j2 Ω y 4 Ω en
serie; de L a la derecha, por arriba, 8 Ω y j4 Ω en serie (con Vo, + del lado de L) hasta el nodo del terminal a;
entre L y a, una fuente de 5∠0° A con la flecha hacia a; de b hacia a, una fuente de corriente controlada 0.2Vo.

Planteo: la fuente controlada impide combinar impedancias. Vth: LCK en a con los terminales abiertos. Zth: fuente de
1 A de prueba que entra por a, con la de 5 A abierta. Comprobación: la corriente de cortocircuito de a a b, calculada
en el circuito original, es Vth/Zth.

Respuesta del libro: Zth = 4.473∠−7.64° Ω, Vth = 7.35∠72.9° V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Z1, Z2 = 4 - 2j, 8 + 4j
    # Circuito abierto: en a llegan Vo/Z2, los 5 A y 0.2Vo, y no sale nada.
    Vo = -5 / (1 / Z2 + 0.2)
    VL = 0.2 * Vo * Z1  # LCK en b: lo que sube por Z1 es lo que baja por la fuente controlada
    Vth = VL - Vo
    # Prueba de 1 A que entra por a, con la fuente de 5 A abierta.
    Vo_p = -1 / (1 / Z2 + 0.2)
    Zth = -Vo_p * (Z1 / Z2 + 1)
    # Cortocircuito: a a tierra, Vo = VL; LCK en L da Vo, y la corriente de a a b es la suma de lo que llega a a.
    Vo_c = -5 / (1 / Z1 + 1 / Z2)
    Isc = Vo_c / Z2 + 5 + 0.2 * Vo_c
    return {'Vth [V]': Vth, 'Zth [Ω]': Zth, 'Isc [A]': Isc, 'Vth/Isc [Ω]': Vth / Isc}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»; un fasor, en forma rectangular."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        if isinstance(valor, complex):  # sin el ruido de redondeo (ni −0) en cada parte
            valor = complex(round(valor.real, 9) + 0.0, round(valor.imag, 9) + 0.0)
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
