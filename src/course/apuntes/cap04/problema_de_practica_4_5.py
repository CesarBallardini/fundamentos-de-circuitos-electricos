"""Problema de práctica 4.5 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 135): superposición con tres fuentes.

Circuito de la figura 4.14, un solo lazo: fuente de 16 V (+ arriba), 6 Ω, el paralelo de 2 Ω con una fuente de 4 A
que lleva corriente hacia la derecha, 8 Ω (por el que circula I hacia la derecha) y la fuente de 12 V (+ arriba).

Planteo: con i2 = I − 4 la corriente del resistor de 2 Ω, la LTK del lazo da 16·I = E1 − E2 + 2·Is; cada fuente
aporta su término.

Respuesta del libro: I = 0.75 A.
"""

import sys


def resolver():
    """La LTK del lazo con cada fuente sola y con las tres; devuelve I, con la unidad en la clave."""

    def corriente(e1, e2, i_s):
        # 16 − 6I − 2(I − Is) − 8I − 12 = 0, con los valores de cada fuente
        return (e1 - e2 + 2 * i_s) / (6 + 2 + 8)

    return {
        'I por 16 V [A]': corriente(16.0, 0.0, 0.0),
        'I por 12 V [A]': corriente(0.0, 12.0, 0.0),
        'I por 4 A [A]': corriente(0.0, 0.0, 4.0),
        'I [A]': corriente(16.0, 12.0, 4.0),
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
