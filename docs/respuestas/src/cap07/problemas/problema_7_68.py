"""Problema 7.68 (Alexander y Sadiku, 3.ª ed., sección 7.7): amplificador no inversor con un capacitor en la salida.

Una llave conecta 4 V, en t = 0, a la entrada de un amplificador no inversor de ganancia 1 + 10k/10k; un capacitor
de 25 µF está en la salida. Con el amplificador ideal la salida es una fuente de tensión: el capacitor no forma
una constante de tiempo y vo salta a 2·4 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'vo(t), t > 0 [V]': 4.0 * (1.0 + 10e3 / 10e3)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
