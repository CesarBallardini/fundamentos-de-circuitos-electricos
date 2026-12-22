"""Ejemplo propio 7.6: el tiempo de actuación de una bobina de disparo.

Un contacto conecta en t = 0 la bobina de disparo de un interruptor (R = 22 Ω, L = 0.11 H) a la batería de la
subestación; el mecanismo se libera cuando la corriente llega a 3 A.

Planteo: respuesta escalón RL desde cero, i = (V/R)(1 − e^(−t/τ)), τ = L/R; el instante del umbral es
td = τ ln[i(∞)/(i(∞) − 3)], para 110 V, 88 V (80 %) y 77 V (70 %); la bobina no dispara si V/R < 3 A.

Resultados de los apuntes: τ = 5 ms, 4.58 ms, 6.93 ms y 9.73 ms; tensión mínima 66 V; i(τ) = 3.161 A con 110 V.
"""

import math
import sys


def resolver():
    """Las magnitudes del ejemplo, con la unidad en la clave."""
    R, L, umbral = 22.0, 0.11, 3.0
    tau = L / R
    resultado = {'τ [ms]': tau * 1e3, 'i(∞) [A]': 110.0 / R}
    for V in (110.0, 88.0, 77.0):
        i_inf = V / R
        resultado[f'td con {V:g} V [ms]'] = tau * math.log(i_inf / (i_inf - umbral)) * 1e3
    resultado['V mínima [V]'] = umbral * R
    resultado['i(τ) con 110 V [A]'] = 110.0 / R * (1.0 - math.exp(-1.0))
    return resultado


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        texto = valor if isinstance(valor, str) else f'{valor:.6g}'
        print(f'{nombre} = {texto} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
