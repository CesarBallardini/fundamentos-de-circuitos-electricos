"""Ejemplo 7.1 (Alexander y Sadiku, 3.ª ed., sección 7.2, pp. 257–258): descarga de un capacitor en una red resistiva.

Figura 7.5: el capacitor de 0.1 F, con vC(0) = 15 V, está en paralelo con 5 Ω y con la serie de 8 Ω y 12 Ω
(ix baja por el de 12 Ω, vx es su tensión). El capacitor ve Req = 5 ∥ (8 + 12) Ω y τ = Req·C; vC = 15e^(−t/τ) y
el divisor da vx = (12/20)vC, ix = vx/12.

Respuesta del libro: vC = 15e^(−2.5t) V, vx = 9e^(−2.5t) V, ix = 0.75e^(−2.5t) A (Req = 4 Ω, τ = 0.4 s).
"""

import sys


def par(*resistencias):
    """Resistencia equivalente de resistores en paralelo."""
    return 1.0 / sum(1.0 / r for r in resistencias)


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, v0 = 0.1, 15.0  # F, V
    R_eq = par(5.0, 8.0 + 12.0)
    tau = R_eq * C
    vx0 = v0 * 12.0 / (8.0 + 12.0)  # divisor de tensión
    ix0 = vx0 / 12.0
    k = 1.0 / tau
    return {
        'R_eq [Ω]': R_eq,
        'τ [s]': tau,
        'vC(t) [V]': f'${v0:.4g}e^{{-{k:.4g}t}}$',
        'vx(t) [V]': f'${vx0:.4g}e^{{-{k:.4g}t}}$',
        'ix(t) [A]': f'${ix0:.4g}e^{{-{k:.4g}t}}$',
        'vx(0) [V]': vx0,
        'ix(0) [A]': ix0,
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
