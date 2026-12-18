"""Problema 6.65 (Alexander y Sadiku, 3.ª ed., sección 6.5): dos inductores cargados que alimentan una caja negra.

Figura 6.87: inductores de 5 H y 20 H, con i1(0) = 4 A e i2(0) = −2 A, se conectan en t = 0 a una caja con
v = 50e^(−200t) mV. Con las referencias de la figura, i1 e i2 salen por el terminal + hacia la caja, así que
di/dt = −v/L en cada uno: i_k(t) = i_k(0) − (1/L_k)(0.05/200)(1 − e^(−200t)). i = i1 + i2 entra a la caja y la
energía que recibe es ∫₀^∞ v·i dt = 0.05·i(∞)/200 + 0.05·(i(0) − i(∞))/400.
"""

import sys


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    v0, a = 0.05, 200.0  # V, 1/s
    d1, d2 = v0 / a / 5, v0 / a / 20  # A, disminución de cada corriente
    i_inf = (4 - d1) + (-2 - d2)  # A, corriente final hacia la caja
    caja = v0 * i_inf / a + v0 * (2 - i_inf) / (2 * a)  # J
    return {
        'a) w 5 H [J]': 0.5 * 5 * 4**2,
        'a) w 20 H [J]': 0.5 * 20 * 2**2,
        'b) w caja [mJ]': caja * 1e3,
        'c) i1(t) [A]': '$3.99995+5\\times 10^{-5}e^{-200t}$',  # 4 − d1 y d1 = 5e−5
        'c) i2(t) [A]': '$-2.0000125+1.25\\times 10^{-5}e^{-200t}$',  # −2 − d2 y d2 = 1.25e−5
        'd) i(t) [A]': '$1.9999375+6.25\\times 10^{-5}e^{-200t}$',  # la suma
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
