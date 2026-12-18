"""Problema 11.38 (Alexander y Sadiku, 3.ª ed., sección 11.5): potencia de tres cargas en paralelo.

220 V rms sobre tres cargas en paralelo: 124 Ω, 20 − j25 Ω y 90 + j80 Ω. Cada carga absorbe Vrms²/Z*; la
suma es S = P + jQ y fp = P/|S|, adelantado si Q < 0.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    Vrms = 220.0  # V
    S = sum(Vrms**2 / z.conjugate() for z in (124 + 0j, 20 - 25j, 90 + 80j))
    return {
        'a) P [W]': S.real,
        'b) Q [VAR]': S.imag,
        'c) fp': S.real / abs(S),
        'fp es': 'adelantado' if S.imag < 0 else 'atrasado',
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
