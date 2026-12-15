"""Problema 2.73 (Alexander y Sadiku, 3.ª ed., sección 2.8): la resistencia desconocida de un medidor.

Figura 2.133: la fuente de corriente I alimenta un amperímetro de 20 Ω en serie con Rx; un potenciómetro
R = 65 Ω conectado en paralelo hace caer la lectura a la mitad. Entonces R toma la misma corriente que la rama del
medidor: R = 20 + Rx.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {'Rx [Ω]': 65.0 - 20.0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
