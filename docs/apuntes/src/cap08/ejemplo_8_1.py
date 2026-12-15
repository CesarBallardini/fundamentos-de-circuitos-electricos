"""Ejemplo 8.1 (Alexander y Sadiku, 3.ª ed., sección 8.2, pp. 315–316): valores iniciales y finales.

La fuente de 12 V alimenta por 4 Ω un inductor de 0.25 H (corriente i); del otro lado, a tierra, el resistor de
2 Ω en serie con un interruptor que se abre en t = 0, y el capacitor de 0.1 F (tensión v). Antes, en cd, el
inductor es un cortocircuito y el capacitor un abierto. Al abrir, la corriente del inductor entra entera al
capacitor, y la LTK da la tensión del inductor; al final, el capacitor abierto corta la corriente.

Respuesta del libro: i(0+) = 2 A, v(0+) = 4 V; di(0+)/dt = 0, dv(0+)/dt = 20 V/s; i(∞) = 0, v(∞) = 12 V.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    Vs, R1, R2, L, C = 12.0, 4.0, 2.0, 0.25, 0.1  # V, Ω, Ω, H, F
    # t < 0, en cd: el inductor es un cortocircuito y el capacitor un abierto.
    i0 = Vs / (R1 + R2)
    v0 = R2 * i0
    # t = 0+: sin la rama de 2 Ω, la corriente del inductor entra entera al capacitor.
    dv0 = i0 / C
    di0 = (Vs - R1 * i0 - v0) / L  # LTK: vL(0+) = 12 − 4i − v
    # t → ∞: el capacitor abierto corta la corriente y queda con la tensión de la fuente.
    return {
        'i(0+) [A]': i0,
        'v(0+) [V]': v0,
        'di/dt(0+) [A/s]': di0,
        'dv/dt(0+) [V/s]': dv0,
        'i(∞) [A]': 0.0,
        'v(∞) [V]': Vs,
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
