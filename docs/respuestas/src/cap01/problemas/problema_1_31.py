"""Problema 1.31 (Alexander y Sadiku, 3.ª ed., sección 1.7): costo anual de una computadora y una lámpara.

Una computadora de 120 W usada 4 h por día y una lámpara de 60 W encendida 8 h por día, durante un año de 365
días, a 0.12 dólares el kWh. W = Σ P·t y costo = W·tarifa.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    por_dia = (120.0 * 4.0 + 60.0 * 8.0) / 1000.0  # kWh
    W = por_dia * 365
    return {'W [kWh]': W, 'costo [dólares]': W * 0.12}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
