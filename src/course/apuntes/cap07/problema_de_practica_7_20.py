"""Problema de práctica 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 296): la carga y la energía de un flash.

Un capacitor de 2 mF cargado a 80 V se descarga en el tubo del flash en 0.8 ms y se recarga con una fuente que entrega
5 mA como máximo (corriente constante).

Planteo: q = CV, w = CV²/2; la corriente y la potencia medias reparten q y w en el tiempo de la descarga; a corriente
constante, la recarga dura q/I.

Respuesta del libro: a) 0.16 C, b) 6.4 J, c) 200 A, d) 8 kW, e) 32 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, V, t_flash, I_carga = 2e-3, 80.0, 0.8e-3, 5e-3
    q = C * V
    w = 0.5 * C * V**2
    return {
        'a) q [C]': q,
        'b) w [J]': w,
        'c) i media [A]': q / t_flash,
        'd) p media [kW]': w / t_flash / 1e3,
        'e) t de recarga [s]': q / I_carga,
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
