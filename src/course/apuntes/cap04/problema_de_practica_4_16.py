"""Problema de práctica 4.16 (Alexander y Sadiku, 3.ª ed., sección 4.10, pp. 157–158): el modelo de un amplificador.

El amplificador se modela con una fuente vs en serie con Rs. En vacío marca 9 V; con un altavoz de 20 Ω, 8 V.

Planteo: vs = voc; la corriente con el altavoz de 20 Ω es iL = vL/20 y Rs = (vs − vL)/iL. Con el modelo, el
divisor de tensión da la tensión con un altavoz de 10 Ω.

Respuesta del libro: 7.2 V.
"""

import sys


def resolver():
    """El modelo de Thevenin del amplificador y la tensión con cada altavoz, con la unidad en la clave."""
    v_s = 9.0  # V, la tensión en vacío
    i_l = 8.0 / 20  # A, con el altavoz de 20 Ω
    r_s = (v_s - 8.0) / i_l  # Ω
    return {
        'vs [V]': v_s,
        'iL con 20 Ω [A]': i_l,
        'Rs [Ω]': r_s,
        'vL con 20 Ω [V]': v_s * 20 / (r_s + 20),
        'v con 10 Ω [V]': v_s * 10 / (r_s + 10),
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
