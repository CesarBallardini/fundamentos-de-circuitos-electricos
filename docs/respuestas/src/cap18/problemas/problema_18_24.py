"""Problema 18.24 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): propiedades con la transformada de un pulso.

Propiedades con F(ω) = (j/ω)(e^(−jω) − 1), la transformada del pulso unitario entre 0 y 1.

Planteo: a) 3 ⇔ 6πδ(ω); b) corrimiento de 2 s; c) jωF; d) f(at) ⇔ F(ω/a)/|a| con a = 2/3 y 5/3. Nota: F corresponde
a f = u(t) − u(t − 1), así que c) es δ(t) − δ(t − 1).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) X(ω)': r'$\dfrac{j}{\omega}(e^{-j\omega} - 1) + 6\pi\delta(\omega)$',
        'b) Y(ω)': r'$\dfrac{j}{\omega}(e^{-j3\omega} - e^{-j2\omega})$',
        'c) H(ω)': r'$1 - e^{-j\omega}$',
        'd) G(ω)': (
            r'$6F(1.5\omega) + 6F(0.6\omega) = \dfrac{4j}{\omega}(e^{-j1.5\omega} - 1) + '
            r'\dfrac{10j}{\omega}(e^{-j0.6\omega} - 1)$'
        ),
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
