"""Problema 14.78 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar la red del problema 14.46.

La red del problema 14.46 (resistores de 1 Ω, 1 H y 1 F) con Km = 1000 y Kf = 10⁴ («escalar los elementos
sensibles a la frecuencia por 10⁴» se interpreta como Kf = 10⁴): R' = KmR, L' = (Km/Kf)L y C' = C/(KmKf).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Km, Kf = 1000, 1e4
    return {"R' [Ω]": 1 * Km, "L' [H]": 1 * Km / Kf, "C' [F]": 1 / (Km * Kf)}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
