"""Ejemplo 7.20 (Alexander y Sadiku, 3.ª ed., sección 7.9, p. 296): unidad de flash.

Figura 7.75: 240 V cargan un capacitor de 2000 µF a través de 6 kΩ (posición 1) y lo descargan sobre la lámpara
de 12 Ω (posición 2). La corriente de carga es máxima con el capacitor descargado y la de descarga con el
capacitor a 240 V; cada proceso dura unas cinco constantes de tiempo; la energía es CV²/2 y la potencia media de
la lámpara, esa energía dividida por el tiempo de descarga.

Respuesta del libro: a) 40 mA; b) 60 s; c) 20 A; d) 57.6 J; e) 480 W.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R1, R2, C = 240.0, 6e3, 12.0, 2000e-6  # V, Ω, Ω, F
    w = 0.5 * C * Vs**2
    t_descarga = 5.0 * R2 * C
    return {
        'a) i carga máx [mA]': Vs / R1 * 1e3,
        'b) t carga [s]': 5.0 * R1 * C,
        'c) i descarga máx [A]': Vs / R2,
        'd) w [J]': w,
        'e) p media [W]': w / t_descarga,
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
