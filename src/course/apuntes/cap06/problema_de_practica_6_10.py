"""Problema de práctica 6.10 (Alexander y Sadiku, 3.ª ed., sección 6.4, p. 230): energía almacenada en cd.

Figura 6.28: fuente de 4 A (hacia arriba) con 3 Ω en paralelo; el inductor de 0.25 H (iL) lleva a un nodo del que
bajan 1 Ω y el capacitor de 2 F (vC). En cd el inductor es un corto y el capacitor se abre: 3 Ω y 1 Ω quedan en
paralelo y la corriente se reparte entre ellos.

Respuesta del libro: 3 V, 3 A, 9 J, 1.125 J.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    iL = 4.0 * 3.0 / (3.0 + 1.0)  # A, divisor de corriente: inductor en corto, capacitor abierto
    vC = 1.0 * iL  # V, tensión del resistor de 1 Ω
    return {'vC [V]': vC, 'iL [A]': iL, 'wC [J]': 0.5 * 2.0 * vC**2, 'wL [J]': 0.5 * 0.25 * iL**2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
