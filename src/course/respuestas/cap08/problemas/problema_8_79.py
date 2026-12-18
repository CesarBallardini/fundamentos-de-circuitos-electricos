"""Problema 8.79 (Alexander y Sadiku, 3.ª ed., sección 8.11): capacitor para amortiguamiento crítico de una carga.

Una carga de 250 mH en paralelo con 12 Ω; se agrega un capacitor en paralelo para que la respuesta sea
críticamente amortiguada. En el RLC paralelo, 1/(2RC) = 1/√(LC) da C = L/(4R²); la frecuencia de 60 Hz no
interviene.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    L, R = 0.25, 12.0  # H, Ω
    return {'C [µF]': L / (4 * R**2) * 1e6}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
