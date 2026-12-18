"""Problema 18.25 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas con polos en el semiplano derecho.

a) 5/(jω − 2); b) 12/(ω² + 4); c) 10/((jω − 1)(jω − 2)).

Planteo: Pares e^(−a|t|) ⇔ 2a/(a² + ω²) y e^(at)u(−t) ⇔ 1/(a − jω) (a > 0); c) fracciones parciales 10/(jω − 2) −
10/(jω − 1). Nota: Un polo en el semiplano derecho, con jω en lugar de s, corresponde a una señal anticausal: la
causal e^(2t)u(t) crece sin límite y no tiene transformada de Fourier.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) g(t)': '$-5e^{2t}u(-t)$',
        'b) h(t)': r'$3e^{-2\lvert t\rvert}$',
        'c) x(t)': '$10(e^{t} - e^{2t})u(-t)$',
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
