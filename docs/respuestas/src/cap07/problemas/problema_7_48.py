"""Problema 7.48 (Alexander y Sadiku, 3.ª ed., sección 7.5): descarga de un capacitor cuando se apaga la fuente.

La fuente u(−t) A, en paralelo con 10 Ω, alimenta por 20 Ω el capacitor de 0.1 F (tensión v, corriente i). Antes,
1 A en 10 Ω con el capacitor abierto: v = 10 V, i = 0. Después la fuente vale 0 y el capacitor se descarga en
10 + 20 Ω (τ = 3 s); i = C dv/dt = −v/30.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0 = 1.0 * 10.0
    tau = (10.0 + 20.0) * 0.1
    i0 = -v0 / (10.0 + 20.0)
    return {
        'v, t < 0 [V]': v0,
        'i, t < 0 [A]': 0.0,
        'v(t), t > 0 [V]': f'${v0:.4g}e^{{-t/{tau:.4g}}}$',
        'i(t), t > 0 [A]': f'${i0:.4g}e^{{-t/{tau:.4g}}}$',
        'τ [s]': tau,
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
