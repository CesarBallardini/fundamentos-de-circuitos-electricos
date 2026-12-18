"""Ejemplo 7.4 (Alexander y Sadiku, 3.ª ed., sección 7.3, p. 263): inductor que se descarga al abrir un interruptor.

Figura 7.16: 40 V y 2 Ω llegan por un interruptor, que se abre en t = 0, a un nodo con 12 Ω a tierra; de ahí 4 Ω
llevan a un nodo con 16 Ω y el inductor de 2 H (i hacia abajo) a tierra. Con el interruptor cerrado el inductor
es un cortocircuito que anula el de 16 Ω: la fuente entrega 40/(2 + 4 ∥ 12) A y el divisor de corriente deja en el
inductor la parte que pasa por 4 Ω. Al abrir, el inductor ve (12 + 4) ∥ 16 Ω.

Respuesta del libro: i(t) = 6e^(−4t) A (i(0) = 6 A, τ = 0.25 s).
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L = 2.0  # H
    i_fuente = 40.0 / (2.0 + par(4.0, 12.0))  # inductor en cortocircuito
    i0 = i_fuente * 12.0 / (12.0 + 4.0)  # divisor de corriente entre 12 Ω y 4 Ω
    tau = L / par(12.0 + 4.0, 16.0)
    return {'i(0) [A]': i0, 'τ [s]': tau, 'i(t) [A]': f'${i0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
