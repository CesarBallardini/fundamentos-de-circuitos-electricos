"""Problema 6.31 (Alexander y Sadiku, 3.ª ed., sección 6.3): dos capacitores en paralelo con corriente por tramos.

Figura 6.63: una fuente de corriente sobre 6 µF ∥ 4 µF, descargados. La corriente sube de 0 a 20 mA en 1 s, queda
en 20 mA hasta 3 s, salta a −20 mA y vuelve en rampa a 0 en 5 s. v = (1/10 µF)∫₀ᵗ is dτ por tramos: t² kV,
2t − 1 kV y, en 3 < t < 5 s, 5 kV + 100(5t² − 50t + 105) V = 0.5t² − 5t + 15.5 kV. Las corrientes se reparten
como las capacitancias: i1 = 0.6 is e i2 = 0.4 is.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    k1, k2 = 6.0 / 10, 4.0 / 10  # fracciones de is: C/Ceq

    def i(k):
        """Texto de la corriente k·is por tramos, en mA (is = 20t, 20 y 10t − 50 mA)."""
        return (
            f'${20 * k:g}t$ en 0 < t < 1 s; {20 * k:g} en 1 < t < 3 s; '
            f'${10 * k:g}t-{50 * k:g}$ en 3 < t < 5 s; 0 después'
        )

    return {
        'v(t) [kV]': '$t^2$ en 0 < t < 1 s; $2t-1$ en 1 < t < 3 s; $0.5t^2-5t+15.5$ en 3 < t < 5 s; 3 en t > 5 s',
        'i1(t) [mA]': i(k1),
        'i2(t) [mA]': i(k2),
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
