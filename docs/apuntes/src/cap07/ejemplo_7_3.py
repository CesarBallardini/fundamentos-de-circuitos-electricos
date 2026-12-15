"""Ejemplo 7.3 (Alexander y Sadiku, 3.ª ed., sección 7.3, pp. 261–262): circuito RL con una fuente dependiente.

Figura 7.13: el inductor de 0.5 H (i hacia abajo, i(0) = 10 A) está en paralelo con 2 Ω (ix hacia abajo) y con
4 Ω en serie con una fuente de tensión dependiente 3i (+ arriba). Con V la tensión del nodo superior, la LCK da
i + V/2 + (V − 3i)/4 = 0: V = −i/3, así que el inductor ve R_Th = 1/3 Ω y τ = L/R_Th. ix = V/2.

Respuesta del libro: i(t) = 10e^(−(2/3)t) A e ix(t) = −1.667e^(−(2/3)t) A para t > 0 (τ = 1.5 s).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    L, i0 = 0.5, 10.0  # H, A
    # LCK en el nodo superior, V(1/2 + 1/4) = i(3/4 − 1): V = −R_Th·i con R_Th = (1 − 3/4)/(1/2 + 1/4).
    R_Th = (1.0 - 3.0 / 4.0) / (1.0 / 2.0 + 1.0 / 4.0)
    tau = L / R_Th
    ix0 = -R_Th * i0 / 2.0
    k = 1.0 / tau
    return {
        'R_Th [Ω]': R_Th,
        'τ [s]': tau,
        'i(t) [A]': f'${i0:.4g}e^{{-{k:.4g}t}}$',
        'ix(t) [A]': f'${ix0:.4g}e^{{-{k:.4g}t}}$',
        'ix(0+) [A]': ix0,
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
