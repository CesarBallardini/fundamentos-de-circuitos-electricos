"""Problema 17.10 (Alexander y Sadiku, 3.ª ed., sección 17.2): pulso de altura Vo en medio período, serie exponencial.

v = Vo en 0 < t < π y 0 en π < t < 2π (T = 2π, ω0 = 1). cn = (1/2π)∫Vo e^(−jnt) dt de 0 a π =
Vo(1 − e^(−jnπ))/(j2πn): −jVo/(nπ) para n impar y 0 para n par; c0 = Vo/2. Los valores, con Vo = 1.
"""

import sys

import numpy as np

T = 2 * np.pi  # período [s]
C0 = 0.5  # valor medio (cd)


def cn(n):
    """Coeficiente complejo cn (n ≥ 1); c(−n) es su conjugado."""
    return -1j / (n * np.pi) * np.mod(n, 2)


def limpio(valores):
    """Lista de números de Python con los restos de redondeo (menos de 1e-12 de la escala) puestos en cero."""
    valores = np.atleast_1d(np.asarray(valores, dtype=complex))
    escala = max(1.0, float(np.max(np.abs(valores))))
    re = np.where(np.abs(valores.real) < 1e-12 * escala, 0.0, valores.real) + 0.0
    im = np.where(np.abs(valores.imag) < 1e-12 * escala, 0.0, valores.imag) + 0.0
    return [complex(r, i) if i else float(r) for r, i in zip(re, im, strict=True)]


def resolver():
    """Las magnitudes pedidas, con la unidad en la clave, como en la página de respuestas."""
    return {
        'cn': r'$-\dfrac{jV_o}{n\pi}$ para $n$ impar; 0 para $n$ par $\neq 0$; $c_0 = \dfrac{V_o}{2}$',
        'v(t)': r'$\dfrac{V_o}{2} - \dfrac{jV_o}{\pi}\displaystyle\sum_{n\ \text{impar}}'
        r'\dfrac{1}{n}e^{jnt}$',
        'c1, c3 con Vo = 1': limpio(cn(np.array([1, 3]))),
    }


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
