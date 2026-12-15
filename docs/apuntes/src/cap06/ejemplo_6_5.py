"""Ejemplo 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2, p. 222): tensiones y energías de dos capacitores en cd.

Figura 6.12: una fuente de 6 mA inyecta en el nodo 1, del que bajan 3 kΩ a la referencia; de 1 a 2, 2 kΩ con un
capacitor de 2 mF en paralelo; de 2 bajan 4 kΩ y la rama de 5 kΩ en serie con un capacitor de 4 mF. En cd los
capacitores se abren: el resistor de 5 kΩ no lleva corriente y 2 kΩ y 4 kΩ en serie quedan en paralelo con 3 kΩ.
Divisor de corriente: i = 6 mA·3/(3 + 2 + 4) = 2 mA; v1 = 2 kΩ·i (capacitor de 2 mF) y v2 = 4 kΩ·i (de 4 mF).

Respuesta del libro: v1 = 4 V, v2 = 8 V, w1 = 16 mJ y w2 = 128 mJ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Is = 6e-3  # A
    i = Is * 3e3 / (3e3 + 2e3 + 4e3)  # divisor de corriente entre 3 kΩ y la rama 2 kΩ + 4 kΩ
    v1 = 2e3 * i  # sobre el capacitor de 2 mF
    v2 = 4e3 * i  # sobre el de 4 mF (el de 5 kΩ no lleva corriente)
    return {
        'v1 [V]': v1,
        'v2 [V]': v2,
        'w1 [mJ]': 0.5 * 2e-3 * v1**2 * 1e3,
        'w2 [mJ]': 0.5 * 4e-3 * v2**2 * 1e3,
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
