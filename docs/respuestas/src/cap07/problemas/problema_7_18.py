"""Problema 7.18 (Alexander y Sadiku, 3.ª ed., sección 7.3): respuesta natural de un RL con dos resistores.

La fuente v(t) llega al paralelo de 2 Ω y 0.4 H, y de ahí 3 Ω van a tierra (vo); i(0) = 1 A en el inductor y
v = 0 para t > 0. Con la fuente en cortocircuito el inductor ve 2 Ω ∥ 3 Ω, τ = L/(2 ∥ 3); la corriente del
inductor se reparte entre 2 Ω y 3 Ω y vo = (2 ∥ 3)·i.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    i0 = 1.0
    R = par(2.0, 3.0)
    tau = 0.4 / R
    vo0 = R * i0
    k = 1.0 / tau
    return {
        'τ [s]': tau,
        'vo(0+) [V]': vo0,
        'vo(∞) [V]': 0.0,
        'vo(t) [V]': f'${vo0:.4g}e^{{-{k:.4g}t}}$',
        'i(t) [A]': f'$e^{{-{k:.4g}t}}$',  # i(0) = 1 A: el coeficiente 1 no se escribe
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
