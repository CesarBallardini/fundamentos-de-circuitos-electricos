"""Ejemplo 14.11 (Alexander y Sadiku, 3.ª ed., sección 14.7, p. 642): diseño de un rechazabanda RLC en serie.

Rechazabanda de la figura 14.37 (RLC en serie con la salida en la rama LC) que rechaza 200 Hz con un ancho de
banda de 100 Hz y R = 150 Ω. Con las fórmulas del resonante en serie: B = R/L da L = R/B con B = 2π·100 rad/s,
y ω0 = 1/√(LC) da C = 1/(ω0²L) con ω0 = 2π·200 rad/s. Con esos elementos, las frecuencias de media potencia
exactas (14.33) son ω1,2 = ∓R/2L + √((R/2L)² + ω0²), y su diferencia es B.

Respuesta del libro: L = 0.2387 H y C = 2.653 µF.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    R = 150.0
    B = 2 * math.pi * 100  # rad/s
    omega0 = 2 * math.pi * 200  # rad/s
    L = R / B
    raiz = math.sqrt((R / (2 * L)) ** 2 + omega0**2)
    f1 = (raiz - R / (2 * L)) / (2 * math.pi)
    f2 = (raiz + R / (2 * L)) / (2 * math.pi)
    return {
        'L [H]': L,
        'C [µF]': 1 / (omega0**2 * L) * 1e6,
        'f0 [Hz]': omega0 / (2 * math.pi),
        'f1 [Hz]': f1,
        'f2 [Hz]': f2,
        'B [Hz]': f2 - f1,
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
