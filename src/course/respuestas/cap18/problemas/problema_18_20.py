"""Problema 18.20 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): transformada de una señal periódica.

a) Transformada de una señal periódica dada por su serie exponencial; b) onda cuadrada de período 2π.

Planteo: a) cada término cn e^(jnω0t) se transforma en 2πcn δ(ω − nω0), como 1 ⇔ 2πδ(ω); b) ω0 = 1 rad/s, c0 = ½ y
cn = 1/(jπn) para n impar (0 para n par). Nota: a) El enunciado omite el factor 2π, que es necesario (por ejemplo,
para f = 1 da 2πδ(ω)).

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F(ω)': r'$2\pi\sum_{n=-\infty}^{\infty} c_n\,\delta(\omega - n\omega_0)$',
        'b) F(ω)': r'$\pi\delta(\omega) - 2j\sum_{n\ \mathrm{impar}}\dfrac{\delta(\omega - n)}{n}$',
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
