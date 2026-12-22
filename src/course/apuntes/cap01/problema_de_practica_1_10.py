"""Problema de práctica 1.10 (Alexander y Sadiku, 3.ª ed., sección 1.8, p. 23): el método de seis pasos.

El problema de práctica pide aplicar el método a los problemas más difíciles del final del capítulo; aquí se aplica al
problema 1.20 (figura 1.31). Nodos: a (+ de la fuente de 30 V), b (nodo central superior), c (nodo superior derecho)
y la referencia abajo. Fuente de 30 V de 0 a a; elemento de 12 V de a a b (+ en a), recorrido por 6 A; elemento Vo
de b a tierra (+ en b), por el que bajan 3 A; dos elementos de 28 V de b a c (+ en b), con Io = 2 A el de arriba y
1 A el del medio; fuente de tensión controlada 5·Io de c a tierra, con el − en c, por la que bajan 3 A.

Paso 4: LTK en la malla de la izquierda, 30 = 12 + Vo. Paso 5: la fuente controlada fija vc = −5·Io; la tensión de los
elementos de 28 V tiene que ser vb − vc, y la suma de las potencias absorbidas, cero.

Respuesta del libro: no la hay (el problema de práctica no tiene datos propios).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    io = 2.0  # A, corriente del elemento superior de 28 V
    vo = 30.0 - 12.0  # LTK en la malla de la izquierda
    vc = -5 * io  # la fuente controlada tiene el − arriba, en c
    potencias = [
        -30.0 * 6.0,  # fuente de 30 V: los 6 A salen por su +
        12.0 * 6.0,  # elemento de 12 V
        vo * 3.0,  # elemento Vo
        28.0 * io,  # elemento superior de 28 V
        28.0 * 1.0,  # elemento del medio de 28 V
        -(5 * io) * 3.0,  # fuente 5·Io: los 3 A entran por su terminal −
    ]
    suma = round(sum(potencias), 9) + 0.0  # sin el ruido de redondeo (ni −0)
    return {'Vo [V]': vo, 'vC [V]': vc, 'v28 [V]': vo - vc, 'suma de potencias absorbidas [W]': suma}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
