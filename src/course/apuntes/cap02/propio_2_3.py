"""Ejemplo propio 2.3 (apuntes del capítulo 2, sección 2.4): lazo con una fuente dependiente.

Un único lazo recorrido en sentido horario por i: una fuente de 18 V (i sale por su +), R1 = 2 Ω, una fuente de
tensión controlada por corriente 4i (i entra por su +) y R2 = 3 Ω. La LTK da −18 + 2i + 4i + 3i = 0.

Resultado de los apuntes: i = 2 A; 4 V, 8 V y 6 V; la fuente entrega 36 W y los otros tres elementos absorben 36 W.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    i = 18 / (2 + 4 + 3)  # A
    v_r1, v_dep, v_r2 = 2 * i, 4 * i, 3 * i
    return {
        'i [A]': i,
        'vR1 [V]': v_r1,
        'vdep [V]': v_dep,
        'vR2 [V]': v_r2,
        'p entregada [W]': 18 * i,
        'p absorbida [W]': (v_r1 + v_dep + v_r2) * i,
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
