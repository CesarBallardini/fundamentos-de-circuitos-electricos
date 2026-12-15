"""Problema 18.11 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): un ciclo de seno.

Pulso senoidal: un ciclo de sen πt entre t = 0 y t = 2, nulo fuera.

Planteo: sen πt = (e^(jπt) − e^(−jπt))/2j; se integra cada exponencial entre 0 y 2. Nota: En ω = ±π la singularidad
es evitable: F(±π) = ∓j.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'F(ω)': r'$\dfrac{\pi(1 - e^{-j2\omega})}{\pi^{2} - \omega^{2}}$',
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
