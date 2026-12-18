"""Problema 18.26 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversas: corrimiento, polo doble, rectángulo.

a) e^(−j2ω)/(1 + jω); b) 1/(jω + 4)²; c) 2u(ω + 1) − 2u(ω − 1), un rectángulo de altura 2 en |ω| < 1.

Planteo: a) corrimiento de 2 s de e^(−t)u(t); b) t e^(−at)u(t) ⇔ 1/(a + jω)²; c) integral inversa (1/2π) ∫ 2e^(jωt)
dω entre −1 y 1.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': '$e^{-(t - 2)}u(t - 2)$',
        'b) h(t)': '$te^{-4t}u(t)$',
        'c) g(t)': r'$\dfrac{2\operatorname{sen} t}{\pi t}$',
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
