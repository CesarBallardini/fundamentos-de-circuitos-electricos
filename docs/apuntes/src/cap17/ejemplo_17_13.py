"""Ejemplo 17.13 (Alexander y Sadiku, 3.ª ed., sección 17.7, pp. 791–792): Fourier de una respuesta transitoria.

Figura 17.38: vs = 12 sen(200πt)u(t) V alimenta 1 Ω en serie con el paralelo de 1 Ω y 1 H; i es la corriente de
la bobina. Visto desde la bobina, el resto es un Thevenin de 6 sen(200πt) V y 0.5 Ω: τ = L/R = 2 s. La solución es
i = Im[sen θ·e^(−t/τ) − cos(200πt + 90° − θ)], con Im = 6/∣0.5 + j200π∣ y θ = tan⁻¹(200π/0.5). En el último de los
diez períodos simulados (de 90 a 100 ms) el coseno promedia cero y queda la exponencial, que el análisis de
Fourier toma como una «cd».

Respuesta del libro: i = (9.549e^(−0.5t) − 9.549 cos 200πt) mA (imprime el paréntesis mal: errata); la tabla de
PSpice da una cd de 8.583 mA, que depende del paso de la simulación.
"""

import math
import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    w, R, L = 200 * math.pi, 0.5, 1.0  # Thevenin visto desde la bobina: 6 sen ωt V y 0.5 Ω
    im = 6 / math.hypot(R, w * L)  # amplitud de la corriente de régimen [A]
    theta = math.atan2(w * L, R)
    tau = L / R
    t0, t1 = 0.09, 0.1  # el último período simulado
    cd = im * math.sin(theta) * tau * (math.exp(-t0 / tau) - math.exp(-t1 / tau)) / (t1 - t0)
    return {'I amplitud [mA]': im * 1e3, 'τ [s]': tau, 'cd del último período [mA]': cd * 1e3}


def texto(valor):
    """Un valor impreso: texto tal cual, número con 6 cifras, lista separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(v) for v in valor)
    return f'{valor:.6g}'


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
