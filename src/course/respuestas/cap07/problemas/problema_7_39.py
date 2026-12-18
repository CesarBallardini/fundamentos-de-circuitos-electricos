"""Problema 7.39 (Alexander y Sadiku, 3.ª ed., sección 7.5): tensión del capacitor antes y después de la llave.

a) 20 V y 4 Ω cargan el capacitor de 2 F; en paralelo, 1 Ω en serie con una llave que se abre en t = 0. Antes,
divisor 1/(4 + 1) de 20 V; después, v(∞) = 20 V y τ = 4 Ω·2 F. b) 12 V, el capacitor de 2 F y 3 Ω forman un lazo
cerrado por una llave que se cierra en t = 0, en paralelo con 4 Ω y una fuente de 2 A. Antes, la fuente fija
8 V sobre 4 Ω y v = 12 − 8 V; después la llave pone en cortocircuito los 4 Ω y la fuente: v(∞) = 12 V, τ = 3·2 s.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    va0, va_inf, tau_a = 20.0 * 1.0 / (4.0 + 1.0), 20.0, 4.0 * 2.0
    vb0, vb_inf, tau_b = 12.0 - 2.0 * 4.0, 12.0, 3.0 * 2.0
    return {
        'a) v, t < 0 [V]': va0,
        'a) τ [s]': tau_a,
        'a) v(t), t > 0 [V]': f'${va_inf:.4g} - {va_inf - va0:.4g}e^{{-t/{tau_a:.4g}}}$',
        'b) v, t < 0 [V]': vb0,
        'b) τ [s]': tau_b,
        'b) v(t), t > 0 [V]': f'${vb_inf:.4g} - {vb_inf - vb0:.4g}e^{{-t/{tau_b:.4g}}}$',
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
