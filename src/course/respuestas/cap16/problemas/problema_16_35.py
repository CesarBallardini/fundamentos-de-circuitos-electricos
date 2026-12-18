"""Problema 16.35 (Alexander y Sadiku, 3.ª ed., sección 16.4): transferencia con una fuente controlada por corriente.

La fuente vs llega al nodo m por un capacitor de 0.5 F (corriente i); una fuente de corriente controlada 2i entra
en m, y de m bajan 1 H y 3 Ω en serie, con vo sobre el resistor. Nodo m, con i = 0.5s(Vs − Vm):

    i + 2i = Vm/(s + 3)   →   Vo = 3Vm/(s + 3) = 4.5s·Vs/(1.5s² + 4.5s + 1)

    H(s) = 3s/(s² + 3s + 2/3), con polos en −0.2417 y −2.758.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'H(s)': r'$\frac{3s}{(s + 0.2417)(s + 2.758)}$',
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
