"""Ejemplo 4.3 (Alexander y Sadiku, 3.ª ed., sección 4.3, p. 131): superposición con dos fuentes.

Figura 4.6: una fuente de 6 V (+ arriba) en serie con 8 Ω llega al nodo n, del que bajan un resistor de 4 Ω
(tensión v, + arriba) y una fuente de 3 A que inyecta hacia arriba. Con la fuente de 3 A abierta, v1 resulta del
divisor de tensión 4/(4 + 8)·6; con la de 6 V en corto, el divisor de corriente lleva 8/(4 + 8)·3 por el 4 Ω.

Respuesta del libro: v1 = 2 V, v2 = 8 V, v = 10 V.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    v1 = 4.0 / (4.0 + 8.0) * 6.0  # 3 A abierta: divisor de tensión
    i3 = 8.0 / (4.0 + 8.0) * 3.0  # 6 V en corto: divisor de corriente
    v2 = 4.0 * i3
    return {'v [V]': v1 + v2, 'v por 6 V [V]': v1, 'v por 3 A [V]': v2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
