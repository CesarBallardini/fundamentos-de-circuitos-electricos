"""Problema 10.59 (Alexander y Sadiku, 3.ª ed., sección 10.6): impedancia de salida con una fuente controlada.

Figura 10.102: una fuente controlada 0.2Vo entra en el nodo A; de A a tierra j40 Ω; de A a B −j2 Ω, cuya tensión es
Vo = VA − VB, y de B a la salida 10 Ω.

Con 1 A de prueba que entra por la salida: esa corriente va de B hacia A por el capacitor, así que
Vo = VA − VB = −1·(−j2) = j2 V; la LCK en A da VA = j40(1 + 0.2Vo), y Zsal = VA − Vo + 10·1.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    I_prueba = 1.0  # entra por la salida
    Vo = -I_prueba * (-2j)  # la corriente va de B hacia A por −j2 Ω
    VA = 40j * (I_prueba + 0.2 * Vo)  # LCK en A
    Zsal = (VA - Vo + 10 * I_prueba) / I_prueba
    return {
        'Zsal [Ω]': Zsal,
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
