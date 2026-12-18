"""Problema 11.58 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja del resistor de 10 kΩ.

La fuente de 0.2∠0° V rms hace circular Io = 0.2/500 A por un resistor de 500 Ω a tierra. Una fuente de
corriente controlada 20Io extrae corriente del nodo c, que tiene 4 kΩ a tierra y, en serie, −j3 kΩ, j1 kΩ y 10 kΩ
hasta tierra. La fuente ve 4 kΩ ∥ (10 − j2) kΩ; S = Irms²·10 kΩ.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Io = 0.2 / 500  # A rms
    Z_rama = -3e3j + 1e3j + 10e3  # −j3 kΩ, j1 kΩ y 10 kΩ en serie
    Vc = -20 * Io / (1 / 4e3 + 1 / Z_rama)  # la fuente 20Io sale del nodo c
    I10k = Vc / Z_rama
    return {'S 10 kΩ [VA]': complex(abs(I10k) ** 2 * 10e3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
