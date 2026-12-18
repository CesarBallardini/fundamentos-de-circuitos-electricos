"""Ejemplo 7.2 (Alexander y Sadiku, 3.ª ed., sección 7.2, pp. 258–259): descarga al abrir un interruptor.

Figura 7.8: 20 V y 3 Ω llegan por un interruptor, que se abre en t = 0, a un nodo con 9 Ω a tierra; de ese nodo,
1 Ω lleva al capacitor de 20 mF (tensión v). Antes de abrir, el capacitor abierto está sobre el divisor 3 Ω–9 Ω:
v(0) = 20·9/12 V. Después se descarga en 1 + 9 Ω, con τ = 10 Ω·20 mF; la energía inicial es Cv(0)²/2.

Respuesta del libro: v(t) = 15e^(−5t) V para t ≥ 0 y wC(0) = 2.25 J.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C = 20e-3  # F
    v0 = 20.0 * 9.0 / (3.0 + 9.0)  # capacitor abierto: divisor de tensión
    tau = (1.0 + 9.0) * C
    w0 = 0.5 * C * v0**2
    return {
        'v(0) [V]': v0,
        'τ [s]': tau,
        'v(t) [V]': f'${v0:.4g}e^{{-{1 / tau:.4g}t}}$',
        'wC(0) [J]': w0,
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
