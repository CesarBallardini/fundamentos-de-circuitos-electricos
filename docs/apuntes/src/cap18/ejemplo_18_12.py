"""Ejemplo 18.12 (Alexander y Sadiku, 3.ª ed., sección 18.7, p. 839): muestreo de una señal telefónica.

Una señal telefónica limitada a W = 5 kHz se muestrea un 60 % por encima de la frecuencia mínima. La mínima es la
razón de Nyquist, 2W, y la frecuencia de muestreo es 1.6 veces esa.

Respuesta del libro: 2W = 10 kHz y fs = 16 kHz.
"""

import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    W = 5.0  # kHz
    nyquist = 2 * W
    return {'razón de Nyquist [kHz]': nyquist, 'fs [kHz]': 1.6 * nyquist}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
