"""Problema 18.18 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): demostración de cuatro propiedades.

Demostraciones de cuatro propiedades con la integral de definición.

Planteo: Cambio de variable o derivación bajo el signo integral en F(ω) = ∫ f(t)e^(−jωt) dt.

Las respuestas son expresiones; el programa las escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'a) F[f(t − t0)]': r'$e^{-j\omega t_0}F(\omega)$, con el cambio $\tau = t - t_0$ en la integral',
        'b) F[df/dt]': r'$j\omega F(\omega)$, integrando por partes, con $f(\pm\infty) = 0$',
        'c) F[f(−t)]': r'$F(-\omega)$, con el cambio $\tau = -t$',
        'd) F[t f(t)]': r'$j\,dF/d\omega$, porque $dF/d\omega = \int(-jt)f(t)e^{-j\omega t}dt$',
    }


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.partition(' [')  # 'F[df/dt]' no tiene unidad: su ']' se queda
        unidad = unidad.removesuffix(']')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
