"""Problema 18.42 (Alexander y Sadiku, 3.ª ed., sección 18.4): corriente de un inductor con sgn y con un pulso.

Fuente de corriente i(t) sobre 2 Ω en paralelo con 1 H; io es la corriente del inductor.

Planteo: Divisor de corriente Io = 2I/(2 + jω). a) I = 2/jω: Io = 2/jω − 2/(2 + jω); b) I = 4(1 − e^(−jω))U(ω), y
2U/(2 + jω) ⇔ (1 − e^(−2t))u(t). Nota: a) Como sgn(t) existe desde t = −∞, el inductor ya conduce −1 A en t = 0.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) io(t) [A]': r'$\operatorname{sgn}(t) - 2e^{-2t}u(t)$',
        'b) io(t) [A]': '$4(1 - e^{-2t})u(t) - 4(1 - e^{-2(t - 1)})u(t - 1)$',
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
