"""Problema de práctica 11.4 (Alexander y Sadiku, 3.ª ed., sección 11.2, p. 464): la potencia de cada elemento.

Figura 11.6 (fasores de pico): fuente de 40∠0° V a la izquierda (+ arriba), resistor de 8 Ω hasta el nodo a, del que
baja un capacitor de −j2 Ω; de a, un inductor de j4 Ω hasta la fuente de 20∠90° V (+ arriba), a la derecha.

Planteo: una ecuación nodal en Va. Con la convención pasiva, cada elemento absorbe S = ½VI* (V e I con la corriente
entrando por el + de V); una fuente con P < 0 entrega potencia. Comprobación: la suma de las cinco potencias
complejas absorbidas es cero.

Respuesta del libro: fuente de 40 V, −60 W; fuente de j20 V, −40 W; resistor, 100 W; los demás, 0 W.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    V1, V2 = 40.0, 20j  # V, pico: 40∠0° y 20∠90°
    R, ZC, ZL = 8.0, -2j, 4j  # Ω
    Va = (V1 / R + V2 / ZL) / (1 / R + 1 / ZC + 1 / ZL)
    IR = (V1 - Va) / R  # de la fuente de 40 V hacia a: sale por su +
    IL = (Va - V2) / ZL  # de a hacia la fuente de j20 V: entra por su +
    IC = Va / ZC  # hacia abajo
    S = {
        'fuente de 40 V': -0.5 * V1 * IR.conjugate(),
        'fuente de j20 V': 0.5 * V2 * IL.conjugate(),
        '8 Ω': 0.5 * abs(IR) ** 2 * R,
        'inductor': 0.5 * abs(IL) ** 2 * ZL,
        'capacitor': 0.5 * abs(IC) ** 2 * ZC,
    }
    salida = {'Va [V]': complex(Va)}
    salida.update({f'P {nombre} [W]': round(complex(s).real, 9) + 0.0 for nombre, s in S.items()})
    salida['Q fuente de 40 V [VAR]'] = S['fuente de 40 V'].imag
    salida['Q fuente de j20 V [VAR]'] = S['fuente de j20 V'].imag
    salida['suma de potencias complejas absorbidas [VA]'] = complex(sum(S.values()))
    return salida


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
