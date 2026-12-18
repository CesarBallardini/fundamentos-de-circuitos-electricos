"""Problema 7.54 (Alexander y Sadiku, 3.ª ed., sección 7.6): otros dos circuitos RL con una llave que se cierra.

a) 2 A en paralelo con 4 Ω, con una rama 12 Ω + llave y la rama 4 Ω + 3.5 H (i). Antes, el divisor de corriente
entre 4 Ω y 4 Ω; después, entre 4 ∥ 12 Ω y 4 Ω; τ = 3.5/(4 + 4 ∥ 12) s. b) Tres ramas en paralelo: 10 V + 2 Ω,
24 V + llave + 6 Ω, y 2 H + 3 Ω (i). Antes, i = 10/(2 + 3); después, el Thevenin de las dos fuentes (Millman)
alimenta 3 Ω; τ = 2/(2 ∥ 6 + 3) s.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    ia0 = 2.0 * 4.0 / (4.0 + 4.0)
    ia_inf = 2.0 * par(4.0, 12.0) / (par(4.0, 12.0) + 4.0)
    tau_a = 3.5 / (4.0 + par(4.0, 12.0))
    ib0 = 10.0 / (2.0 + 3.0)
    VTh = (10.0 / 2.0 + 24.0 / 6.0) / (1.0 / 2.0 + 1.0 / 6.0)  # Millman
    ib_inf = VTh / (par(2.0, 6.0) + 3.0)
    tau_b = 2.0 / (par(2.0, 6.0) + 3.0)
    return {
        'a) i, t < 0 [A]': ia0,
        'a) τ [s]': tau_a,
        'a) i(t), t > 0 [A]': f'${ia_inf:.4g} + {ia0 - ia_inf:.4g}e^{{-{1 / tau_a:.4g}t}}$',
        'b) i, t < 0 [A]': ib0,
        'b) τ [s]': tau_b,
        'b) i(t), t > 0 [A]': f'${ib_inf:.4g} - {ib_inf - ib0:.4g}e^{{-{1 / tau_b:.4g}t}}$'.replace(' 1e', ' e'),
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
