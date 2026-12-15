"""Problema 7.41 (Alexander y Sadiku, 3.ª ed., sección 7.5): carga de un capacitor al cerrar la llave.

12 V, 6 Ω y una llave que se cierra en t = 0 llegan al paralelo de 30 Ω y 1 F. Antes, el capacitor se descargó en
30 Ω: v(0) = 0. Después, el Thevenin visto por el capacitor es 12·30/36 V con 6 ∥ 30 Ω, τ = RTh·C.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_inf = 12.0 * 30.0 / (6.0 + 30.0)
    tau = par(6.0, 30.0) * 1.0
    return {
        'τ [s]': tau,
        'v(0+) [V]': 0.0,
        'v(∞) [V]': v_inf,
        'v(t) [V]': f'${v_inf:.4g} - {v_inf:.4g}e^{{-t/{tau:.4g}}}$',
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
