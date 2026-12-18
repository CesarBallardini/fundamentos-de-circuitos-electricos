"""Problema 10.68 (Alexander y Sadiku, 3.ª ed., sección 10.6): Thevenin con dos fuentes controladas.

Figura 10.111: con ω = 10 rad/s: la fuente de 6 sen 10t V, 4 Ω (corriente io) y una fuente controlada vo/3 forman
una parte; la otra es una fuente controlada 4io que entra en el terminal a, con 1/20 F y 1 H de a a tierra
(tensión vo).

Las dos partes se acoplan sólo por las fuentes controladas: io = (Vs − vo/3)/4 y vo = 4io·Zp, con
Zp = −j2 ∥ j10 = −j2.5 Ω. Entonces Vth = Zp·Vs/(1 + Zp/3) y, con 1 A de prueba y Vs = 0, Zth = Zp/(1 + Zp/3).
"""

import sys


def par(*z):
    """Impedancia equivalente de impedancias en paralelo."""
    return 1 / sum(1 / x for x in z)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vs = -6j  # 6 sen 10t = 6 cos(10t − 90°)
    Zp = par(1 / (1j * 10 / 20), 1j * 10 * 1)  # 1/20 F ∥ 1 H: −j2.5 Ω
    Vth = Zp * Vs / (1 + Zp / 3)  # vo = Zp·(Vs − vo/3)
    Zth = Zp / (1 + Zp / 3)  # vo = Zp·(1 − vo/3)
    return {
        'Zth [Ω]': Zth,
        'Vth [V]': Vth,
    }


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
