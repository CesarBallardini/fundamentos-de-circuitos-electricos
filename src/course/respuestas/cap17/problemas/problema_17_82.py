"""Problema 17.82 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): potencia a partir de los cn.

Los coeficientes complejos de n = 0…5 tienen módulos 10, 8.5, 4.2, 2.1, 0.5 y 0.2 V. Parseval:
Vrms² = c0² + 2Σ∣cn∣² (cada armónica aparece en n y −n), y P = Vrms²/R. Las fases no influyen.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    modulos = [10.0, 8.5, 4.2, 2.1, 0.5, 0.2]  # ∣cn∣ de n = 0…5 [V]
    return {'P [W]': (modulos[0] ** 2 + 2 * sum(m**2 for m in modulos[1:])) / 4}


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
