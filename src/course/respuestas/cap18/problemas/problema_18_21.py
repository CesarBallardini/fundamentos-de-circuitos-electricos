"""Problema 18.21 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): integral de senc² por Parseval.

Integral de senc² con Parseval aplicado a un pulso rectangular de ancho 2a.

Planteo: Parseval con f = u(t + a) − u(t − a): ∫ f² dt = 2a y F = 2a senc(aω); 2a = (1/2π)·4a²·∫ senc²(aω) dω.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'resultado': (
            r'$\int_{-\infty}^{\infty}\left(\dfrac{\operatorname{sen} '
            r'a\omega}{a\omega}\right)^{2}d\omega = \dfrac{\pi}{a}$'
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
