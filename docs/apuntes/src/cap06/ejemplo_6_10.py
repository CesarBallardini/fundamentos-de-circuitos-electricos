"""Ejemplo 6.10 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 230): energía almacenada en cd.

Figura 6.27: fuente de 12 V, resistor de 1 Ω hasta un nodo del que bajan 4 Ω en serie con un capacitor de 1 F y
5 Ω en serie con un inductor de 2 H. En cd el capacitor se abre y el inductor es un corto: queda un lazo de
1 Ω + 5 Ω, y vC es la tensión del resistor de 5 Ω (por el de 4 Ω no circula corriente).

Respuesta del libro: i = iL = 2 A, vC = 10 V, wC = 50 J y wL = 4 J.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = 12.0 / (1.0 + 5.0)  # A, capacitor abierto e inductor en corto
    vC = 5.0 * i  # V
    return {'i [A]': i, 'vC [V]': vC, 'iL [A]': i, 'wC [J]': 0.5 * 1.0 * vC**2, 'wL [J]': 0.5 * 2.0 * i**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
