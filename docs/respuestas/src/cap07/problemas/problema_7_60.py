"""Problema 7.60 (Alexander y Sadiku, 3.ª ed., sección 7.6): tensión de un inductor con una fuente de corriente.

4u(t) A, 5 Ω, 8 H y 20 Ω (v) en paralelo; el inductor parte sin corriente. τ = L/(5 ∥ 20); la corriente del
inductor va de 0 a 4 A y v = L di/dt, que en 0+ vale L·4 A/τ.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    tau = 8.0 / par(5.0, 20.0)
    v0 = 8.0 * 4.0 / tau
    return {'τ [s]': tau, 'v(0+) [V]': v0, 'v(∞) [V]': 0.0, 'v(t) [V]': f'${v0:.4g}e^{{-t/{tau:.4g}}}$'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
