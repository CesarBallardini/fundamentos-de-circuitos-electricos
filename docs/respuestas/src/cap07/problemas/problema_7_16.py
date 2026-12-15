"""Problema 7.16 (Alexander y Sadiku, 3.ª ed., sección 7.3): constantes de tiempo en forma literal.

a) R1, la rama R2 + L y R3 están en paralelo: el inductor ve R2 + R1 ∥ R3. b) L1 ∥ L2 está en serie con R1 ∥ R2, y
R3 cierra el lazo: los inductores en paralelo equivalen a L1L2/(L1 + L2) y ven R3 + R1 ∥ R2. En las dos,
τ = Leq/RTh; las respuestas son expresiones, que el programa escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) τ': r'$\dfrac{L}{R_2 + R_1R_3/(R_1+R_3)}$',
        'b) τ': r'$\dfrac{L_1L_2/(L_1+L_2)}{R_3 + R_1R_2/(R_1+R_2)}$',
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
