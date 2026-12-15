"""Ejemplo 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 130): escalera resuelta hacia atrás.

Figura 4.4: una fuente Is = 15 A en serie con 6 Ω llega al nodo 2; del nodo 2 baja un resistor de 7 Ω y un
resistor de 2 Ω lo une con el nodo 1; del nodo 1 baja uno de 4 Ω y sale la rama 3 Ω + 5 Ω, por la que baja Io.
Linealidad: se supone Io = 1 A y se recorre la escalera hacia la fuente (V1 = 8Io, I1 = V1/4, I2 = I1 + Io,
V2 = V1 + 2I2, I3 = V2/7, I4 = I2 + I3); la fuente que produciría Io = 1 A es I4, y la real da Io = 15/I4.

Respuesta del libro: con Io = 1 A, Is = 5 A; la fuente de 15 A da Io = 3 A.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    io = 1.0  # valor supuesto
    v1 = (3.0 + 5.0) * io
    i1 = v1 / 4.0
    i2 = i1 + io  # LCK en el nodo 1
    v2 = v1 + 2.0 * i2
    i3 = v2 / 7.0
    i4 = i2 + i3  # LCK en el nodo 2: la corriente de fuente que da Io = 1 A
    return {'Is para Io = 1 A [A]': i4, 'Io [A]': 15.0 / i4 * io}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
