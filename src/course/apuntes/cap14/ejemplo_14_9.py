"""Ejemplo 14.9 (Alexander y Sadiku, 3.ª ed., sección 14.6, p. 637): la resonancia de un tanque con pérdidas.

Figura 14.28: la fuente de corriente Im cos ωt alimenta en paralelo un capacitor de 0.1 F, una resistencia de
10 Ω y una rama de 2 H en serie con 2 Ω. La admitancia de entrada es
Y = j0.1ω + 1/10 + 1/(2 + j2ω) = 0.1 + 2/(4 + 4ω²) + j(0.1ω − 2ω/(4 + 4ω²)).
En la resonancia su parte imaginaria se anula: 0.1(4 + 4ω²) = 2, es decir ω0² = (2/0.1 − 4)/4.

Respuesta del libro: ω0 = 2 rad/s.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    C, L, R2 = 0.1, 2.0, 2.0
    # Im Y = ωC − ωL/(R2² + ω²L²) = 0  ⇒  C(R2² + ω²L²) = L
    omega0 = math.sqrt((L / C - R2**2) / L**2)
    return {'ω0 [rad/s]': omega0}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
