"""Ejemplo 13.8 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 578): reflejar al secundario sin olvidar los puntos.

Figura 13.37: 120∠0° V (eficaz), 4 Ω y −j6 Ω hasta un ideal 1:2 con el punto del primario abajo y el del
secundario arriba; carga de 20 Ω (Vo). V2 = −2V1 e I2 = −I1/2. Reflejando al secundario, la impedancia del
primario se multiplica por 4 y la fuente por −2: I2 = −240/(4(4 − j6) + 20); Vo = 20I2; I1 = −2I2; S = Vs·I1∗.

Respuesta del libro: I1 = 11.09∠33.69° A, Vo = 110.9∠213.69° V, S = 1330.8∠−33.69° VA.
"""

import sys


def texto(valor):
    """Cómo se imprime un valor: un complejo como a+bj, sin residuos de redondeo; una lista, separada por comas."""
    if isinstance(valor, str):
        return valor
    if isinstance(valor, list):
        return ', '.join(texto(x) for x in valor)
    if isinstance(valor, complex):
        tope = 1e-9 * abs(valor)
        valor = complex(*(0.0 if abs(x) <= tope else x for x in (valor.real, valor.imag)))
    return f'{valor:.6g}'


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave."""
    n = 2.0
    I2 = -n * 120 / (n**2 * (4 - 6j) + 20)  # el signo menos es el de V2 = −nV1
    I1 = -n * I2
    return {'I1 [A]': I1, 'Vo [V]': 20 * I2, 'S [VA]': 120 * I1.conjugate()}


def main():
    """Imprime cada magnitud: «nombre = valor unidad»."""
    sys.stdout.reconfigure(encoding='utf-8')  # Ω y °, también al redirigir la salida en Windows
    for clave, valor in resolver().items():
        nombre, _, unidad = clave.removesuffix(']').partition(' [')
        print(f'{nombre} = {texto(valor)} {unidad}'.rstrip())


if __name__ == '__main__':
    main()
