"""Problema 7.51 (Alexander y Sadiku, 3.ª ed., sección 7.6): respuesta de escalón de un RL, por integración.

RL serie con una fuente Vs aplicada en t = 0 y corriente inicial I0. La LTK da Vs = Ri + L di/dt; separando
variables, di/(i − Vs/R) = −(R/L) dt, e integrando de I0 a i y de 0 a t, ln[(i − Vs/R)/(I0 − Vs/R)] = −t/τ con
τ = L/R. La respuesta es una expresión: el programa la escribe como texto.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'i(t)': r'$\dfrac{V_s}{R} + \left(I_0 - \dfrac{V_s}{R}\right)e^{-t/\tau}$, con $\tau = L/R$',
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
