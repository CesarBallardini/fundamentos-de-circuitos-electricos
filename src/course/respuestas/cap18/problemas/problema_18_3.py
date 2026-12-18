"""Problema 18.3 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): rampa impar entre −2 y 2.

Rampa f = t/2 entre −2 y 2 (de −1 a 1), nula fuera.

Planteo: Señal impar: F = −2j ∫ (t/2) sen ωt dt entre 0 y 2, por partes.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'F(ω)': r'$\dfrac{j(2\omega\cos 2\omega - \operatorname{sen} 2\omega)}{\omega^{2}}$',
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
