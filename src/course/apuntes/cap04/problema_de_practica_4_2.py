"""Problema de práctica 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 130): salida supuesta y escala.

Circuito de la figura 4.5: fuente de 10 V con un resistor de 5 Ω en paralelo; un resistor de 12 Ω lleva al
resistor de 8 Ω, con la tensión Vo.

Planteo: con Vo = 1 V se recorre el circuito hacia la fuente (I = Vo/8, vs = Vo + 12·I) y el resultado se escala
por 10 V / vs.

Respuesta del libro: Vo = 4 V.
"""

import sys


def resolver():
    """Recorre el circuito hacia atrás con Vo = 1 V, escala por la fuente real y devuelve las magnitudes."""
    vo_supuesta = 1.0  # V
    i = vo_supuesta / 8  # A, por los resistores de 8 Ω y de 12 Ω
    vs = vo_supuesta + 12 * i  # V, la fuente que daría Vo = 1 V
    return {
        'vs con Vo de 1 V [V]': vs,
        'Vo [V]': 10 / vs * vo_supuesta,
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
