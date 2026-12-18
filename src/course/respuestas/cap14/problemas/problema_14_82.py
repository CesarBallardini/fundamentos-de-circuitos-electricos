"""Problema 14.82 (Alexander y Sadiku, 3.ª ed., sección 14.9): escalar un pasabajas activo.

Pasabajas inversor con 1 Ω a la entrada y 2 Ω en paralelo con 1 F en la realimentación, escalado con Kf = 200 y
un capacitor de 1 µF: C' = C/(KmKf) da Km = 1/(200 × 10⁻⁶), y R' = KmR. (El circuito dibujado tiene la esquina
en 1/(RfCf) = 0.5 rad/s, no en 1 rad/s; véase la nota de la respuesta.)
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Kf, C, C2 = 200, 1.0, 1e-6
    Km = C / (C2 * Kf)  # C' = C/(KmKf)
    return {'Km': Km, "Ri' [Ω]": 1 * Km, "Rf' [Ω]": 2 * Km, "Cf' [F]": C2}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
