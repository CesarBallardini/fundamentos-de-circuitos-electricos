"""Problema 1.2 (Alexander y Sadiku, 3.ª ed., sección 1.3): corriente a partir de la carga.

La corriente es la derivada de la carga, i = dq/dt, término a término y con la unidad de q:
a) q = 3t + 8 mC da 3 mA (constante); b) q = 8t² + 4t − 2 C da 16t + 4 A; c) q = 3e^−t − 5e^−2t nC da
−3e^−t + 10e^−2t nA; d) q = 10 sen 120πt pC da 1200π cos 120πt pA = 1.2π cos 120πt nA; e) q = 20e^−4t cos 50t μC,
por la regla del producto, da −e^−4t (80 cos 50t + 1000 sen 50t) μA.

Las respuestas son funciones del tiempo: se imprimen como texto, con la fórmula en LaTeX.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) i [mA]': '3',
        'b) i [A]': '$16t+4$',
        'c) i [nA]': '$-3e^{-t}+10e^{-2t}$',
        'd) i [nA]': r'$1.2\pi\cos(120\pi t)$',
        'e) i [μA]': r'$-e^{-4t}\,(80\cos 50t+1000\sin 50t)$',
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
