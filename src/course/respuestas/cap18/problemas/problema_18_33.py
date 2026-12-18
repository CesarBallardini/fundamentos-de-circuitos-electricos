"""Problema 18.33 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversa de un seno recortado y de un pulso.

a) 2 sen πω para |ω| < 1, cero fuera; b) (sen 2ω − sen ω)/ω + j(cos 2ω − cos ω)/ω.

Planteo: a) F es impar: f = (j/π) ∫ sen πω sen ωt dω entre −1 y 1, con producto a suma de cosenos; b) se agrupa F =
(j/ω)(e^(−j2ω) − e^(−jω)) = (e^(−jω) − e^(−j2ω))/jω, la de un pulso entre 1 y 2. Nota: a) f es imaginaria pura
porque F es real e impar; en t = ±π la singularidad es evitable, f(±π) = ±j/π.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) f(t)': r'$\dfrac{2j\operatorname{sen} t}{\pi^{2} - t^{2}}$',
        'b) f(t)': '$u(t - 1) - u(t - 2)$',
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
