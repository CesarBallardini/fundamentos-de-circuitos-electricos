"""Problema 7.42 (Alexander y Sadiku, 3.ª ed., sección 7.5): la misma llave, cerrándose o abriéndose.

12 V, 2 Ω y una llave llegan al paralelo de 4 Ω y 3 F (vo). a) La llave se cierra: el capacitor, descargado, se
carga hacia el divisor 4/6 de 12 V con τ = (2 ∥ 4)·3 F. b) La llave se abre: el capacitor, cargado a 8 V, se
descarga en 4 Ω con τ = 4·3 s.
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v_div = 12.0 * 4.0 / (2.0 + 4.0)
    tau_a = par(2.0, 4.0) * 3.0
    tau_b = 4.0 * 3.0
    return {
        'a) τ [s]': tau_a,
        'a) vo(t) [V]': f'${v_div:.4g} - {v_div:.4g}e^{{-t/{tau_a:.4g}}}$',
        'b) τ [s]': tau_b,
        'b) vo(t) [V]': f'${v_div:.4g}e^{{-t/{tau_b:.4g}}}$',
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
