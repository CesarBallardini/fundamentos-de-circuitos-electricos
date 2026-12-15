"""Problema 8.12 (Alexander y Sadiku, 3.ª ed., sección 8.3): capacitancia para cada tipo de respuesta.

RLC serie con R = 20 Ω y L = 0.6 H. α = R/2L no depende de C; ω0 = 1/√(LC) baja al subir C. El amortiguamiento
crítico, α = ω0, da C = 4L/R²; una C mayor da ω0 < α (sobreamortiguado) y una menor, ω0 > α (subamortiguado).
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    R, L = 20.0, 0.6  # Ω, H
    c_critico = 4 * L / R**2 * 1e3  # mF
    return {
        'C crítico [mF]': c_critico,
        'a) sobreamortiguado': f'C > {c_critico:g} mF',
        'b) críticamente amortiguado': f'C = {c_critico:g} mF',
        'c) subamortiguado': f'C < {c_critico:g} mF',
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
