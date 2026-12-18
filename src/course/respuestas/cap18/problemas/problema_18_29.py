"""Problema 18.29 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas de impulsos, rectángulo y coseno.

a) 4δ(ω + 3) + δ(ω) + 4δ(ω − 3); b) 4u(ω + 2) − 4u(ω − 2); c) 6 cos 2ω.

Planteo: a) δ(ω ∓ ω0) ⇔ e^(±jω0t)/2π; b) integral inversa entre −2 y 2; c) 6 cos 2ω = 3e^(j2ω) + 3e^(−j2ω) y
e^(−jωt0) ⇔ δ(t − t0).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': r'$\dfrac{1}{2\pi} + \dfrac{4}{\pi}\cos 3t$',
        'b) g(t)': r'$\dfrac{4\operatorname{sen} 2t}{\pi t}$',
        'c) h(t)': r'$3\delta(t + 2) + 3\delta(t - 2)$',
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
