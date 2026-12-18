"""Problema 18.43 (Alexander y Sadiku, 3.ª ed., sección 18.4): RC paralelo con una exponencial.

Fuente de corriente 5e^(−t)u(t) A sobre 40 Ω en paralelo con 20 mF; vo es la tensión del paralelo.

Planteo: Vo = Is/(1/40 + j0.02ω) = 250/((1 + jω)(1.25 + jω)), fracciones parciales.

La respuesta es una expresión; el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'vo(t) [V]': '$1000(e^{-t} - e^{-1.25t})u(t)$',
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
