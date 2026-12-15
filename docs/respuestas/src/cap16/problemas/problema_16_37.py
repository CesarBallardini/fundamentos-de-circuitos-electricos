"""Problema 16.37 (Alexander y Sadiku, 3.ª ed., sección 16.4): admitancias de una red con fuente controlada.

La fuente vs llega al nodo x por 3 Ω (corriente i1); de x bajan 0.5 F y, por un inductor de 2 H (corriente i2),
una fuente de tensión controlada 4vx. b) La corriente del inductor es I2 = (Vx − 4Vx)/(2s) = −1.5Vx/s.
a) El nodo x con esa I2, (Vs − Vx)/3 = 0.5s·Vx − 1.5Vx/s, da Vx = s·Vs/(1.5s² + s − 4.5), y

    I1/Vs = (1 − Vx/Vs)/3 = (s² − 3)/(3s² + 2s − 9)

con un polo en +1.43: la red es inestable.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) I1/Vs [S]': r'$\frac{0.3333s^{2} - 1}{(s - 1.431)(s + 2.097)}$',
        'b) I2/Vx [S]': r'$-\frac{1.5}{s}$',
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
