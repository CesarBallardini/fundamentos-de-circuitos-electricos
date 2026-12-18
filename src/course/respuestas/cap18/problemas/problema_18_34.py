"""Problema 18.34 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): inversa de una escalera en frecuencia.

F(ω) en escalera: 20 para |ω| < 1, 10 para 1 < |ω| < 2 y cero fuera.

Planteo: F = 10·[rectángulo |ω| < 2] + 10·[rectángulo |ω| < 1]; por dualidad con el pulso, un rectángulo de altura
A en |ω| < W tiene inversa A sen(Wt)/(πt). Nota: La figura rotula t el eje horizontal; por ser F(ω), es ω.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'f(t)': r'$\dfrac{10(\operatorname{sen} 2t + \operatorname{sen} t)}{\pi t}$',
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
