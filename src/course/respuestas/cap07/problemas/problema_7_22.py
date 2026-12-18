"""Problema 7.22 (Alexander y Sadiku, 3.ª ed., sección 7.3): descarga de un inductor con su resistencia en serie.

5 Ω, la rama 2 H + 1 Ω (corriente i hacia abajo, i(0) = 10 A) y 20 Ω (tensión v) están en paralelo. El inductor
ve 1 Ω en serie con 5 ∥ 20 Ω, τ = L/(1 + 5 ∥ 20); su corriente vuelve por 5 ∥ 20 Ω, así que v = −(5 ∥ 20)·i.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 10.0
    tau = 2.0 / (1.0 + par(5.0, 20.0))
    v0 = -par(5.0, 20.0) * i0
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'i(0+) [A]': i0,
        'i(∞) [A]': 0.0,
        'i(t) [A]': f'${i0:.4g}e^{{-{k:.4g}t}}$',
        'v(t) [V]': f'${v0:.4g}e^{{-{k:.4g}t}}$',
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
