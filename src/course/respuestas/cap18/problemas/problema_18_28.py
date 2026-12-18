"""Problema 18.28 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas de transformadas con impulsos.

Inversas de transformadas con impulsos: πδ(ω), 10δ(ω + 2), 20δ(ω − 1) y 5πδ(ω), por factores racionales.

Planteo: G(ω)δ(ω − ω0) = G(ω0)δ(ω − ω0) y δ(ω − ω0) ⇔ e^(jω0t)/2π; d) 5πδ(ω)/(5 + jω) = πδ(ω) y 5/(jω(5 + jω)) =
1/jω − 1/(5 + jω), así que suma U(ω) − 1/(5 + jω). Nota: b) y c) son exponenciales complejas: la transformada no
tiene la simetría de una señal real (F(−ω) igual al conjugado de F(ω)).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': r'$\dfrac{1}{20}$',
        'b) f(t)': r'$\dfrac{(-2 + j)e^{-j2t}}{2\pi}$',
        'c) f(t)': r'$\dfrac{(1 - j)e^{jt}}{\pi}$',
        'd) f(t)': '$(1 - e^{-5t})u(t)$',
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
