"""Problema 7.19 (Alexander y Sadiku, 3.ª ed., sección 7.3): inductor con una fuente de corriente dependiente.

10 Ω a tierra, el inductor de 6 H (corriente i, i(0) = 2 A) y, en el otro extremo (nodo b), una fuente de
corriente dependiente 0.5i hacia tierra y 40 Ω. La LCK en b, i = 0.5i + vb/40, da vb = 20i: el inductor ve
10 + 20 Ω y τ = L/30 Ω.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 2.0
    R_b = 40.0 * (1.0 - 0.5)  # vb/i, de la LCK en b
    tau = 6.0 / (10.0 + R_b)
    return {'τ [s]': tau, 'i(0+) [A]': i0, 'i(∞) [A]': 0.0, 'i(t) [A]': f'${i0:.4g}e^{{-{1 / tau:.4g}t}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
