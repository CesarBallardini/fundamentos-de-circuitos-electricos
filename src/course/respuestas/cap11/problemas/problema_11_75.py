"""Problema 11.75 (Alexander y Sadiku, 3.ª ed., sección 11.8): potencia de tres cargas en paralelo.

240 V rms y 50 Hz sobre 80 − j50 Ω, 120 + j70 Ω y 60 Ω en paralelo. S = Σ Vrms²/Z*; fp = P/|S|.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    S = sum(240**2 / z.conjugate() for z in (80 - 50j, 120 + 70j, 60 + 0j))
    return {'a) S [VA]': S, 'b) fp': S.real / abs(S), 'fp es': 'adelantado' if S.imag < 0 else 'atrasado'}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
