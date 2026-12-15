"""Problema 18.1 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): dos pulsos de signo opuesto.

Dos pulsos rectangulares de altura 1, uno positivo entre −2 y −1 y otro negativo entre 1 y 2.

Planteo: La señal es impar: F = −2j ∫ f(t) sen ωt dt sobre t > 0, con f = −1 entre 1 y 2.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'F(ω)': r'$\dfrac{2j(\cos\omega - \cos 2\omega)}{\omega}$',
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
