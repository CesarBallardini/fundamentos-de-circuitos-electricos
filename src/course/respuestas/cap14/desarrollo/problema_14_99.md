*Planteo.*
Un circuito en serie (esquema propio) tiene una resistencia de 100 Ω y, a 2 MHz, una reactancia capacitiva de 5 kΩ y una inductiva de 300 Ω.
Se piden la frecuencia de resonancia y el ancho de banda.

*Ecuaciones.*
La reactancia inductiva crece con la frecuencia y la capacitiva decrece: $X_L(f) = 300\,(f/f_a)$ y $X_C(f) = 5000\,(f_a/f)$, con $f_a = 2\,\text{MHz}$.
En la resonancia son iguales, y el ancho de banda del RLC en serie es $R/L$:

$$
f_0 = f_a\sqrt{\frac{X_C}{X_L}},
\qquad
L = \frac{X_L}{2\pi f_a},
\qquad
B = \frac{R}{L}
$$

*Solución.*

$$
f_0 = 2\,\text{MHz}\sqrt{\frac{5000}{300}} = 8.16497\,\text{MHz}
$$

$$
L = \frac{300}{2\pi \cdot 2 \times 10^6} = 23.8732\,\mu\text{H},
\qquad
B = \frac{100}{23.8732 \times 10^{-6}} = 4.18879 \times 10^6\,\text{rad/s} = 666.667\,\text{kHz}
$$

*Verificación.*
En $f_0$ las dos reactancias valen $300 \cdot 8.16497/2 = 1224.74\,\Omega$ y $5000 \cdot 2/8.16497 = 1224.74\,\Omega$: se anulan entre sí.
Por otro camino, $C = 1/(2\pi \cdot 2 \times 10^6 \cdot 5000) = 15.9155\,\text{pF}$ y $1/(2\pi\sqrt{LC}) = 8.16497\,\text{MHz}$.
El factor de calidad es $Q = f_0/B = 12.2474 = 1224.74/100$, la reactancia en la resonancia sobre la resistencia.
La netlist de la caja simula el circuito con esos $L$ y $C$ y da la misma $f_0$.
