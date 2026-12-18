"""Problema 3.6 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): un supernodo con una fuente de 10 V.

Figura 3.55: 12 V (+ en L) a tierra; 4 Ω de L a vo; 6 Ω de vo a tierra; 10 V (+ en vo, − en R) y 2 Ω de R a tierra.
I1 baja por la fuente de 12 V, I2 por el 6 Ω e I3 por el 2 Ω. Supernodo vo–R con vR = vo − 10:
(vo − 12)/4 + vo/6 + (vo − 10)/2 = 0. I1 es la corriente que entra a la fuente por su borne + desde L, que es la
que llega a L por el 4 Ω cambiada de signo: I1 = (vo − 12)/4.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    vo = (12 / 4 + 10 / 2) / (1 / 4 + 1 / 6 + 1 / 2)  # LCK en el supernodo vo–R
    return {
        'vo [V]': vo,
        'I1 [A]': (vo - 12) / 4,
        'I2 [A]': vo / 6,
        'I3 [A]': (vo - 10) / 2,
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
