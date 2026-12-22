*Planteo.*
Un capacitor de 4 mF tiene 50 V hasta $t = 0$, y después $v = Ae^{-100t} + Be^{-600t}\,\text{V}$; su corriente inicial es $i(0^+) = 2\,\text{A}$.
Se piden a) las constantes $A$ y $B$, b) la energía almacenada en $t = 0$ y c) la corriente para $t > 0$, con la convención pasiva.

*Ecuaciones.*
La tensión de un capacitor es continua, así que $v(0^+) = v(0^-) = 50\,\text{V}$; la corriente inicial es $C$ por la derivada en $0^+$:

$$
A + B = 50, \qquad C\,(-100A - 600B) = 2
$$

*Solución.*
a) La segunda ecuación, dividida por $-100C = -0.4$, da $A + 6B = -5$; restando la primera, $5B = -55$:

$$
B = -11\,\text{V}, \qquad A = 61\,\text{V}
$$

b) Con 50 V en $t = 0$,

$$
w(0) = \frac{1}{2} \cdot 4 \times 10^{-3} \cdot 50^2 = 5\,\text{J}
$$

c) Derivando,

$$
i(t) = 4 \times 10^{-3}\left(-100 \cdot 61\,e^{-100t} + 600 \cdot 11\,e^{-600t}\right) = -24.4e^{-100t} + 26.4e^{-600t}\,\text{A}
$$

*Verificación.*
En $t = 0^+$, $i = -24.4 + 26.4 = 2\,\text{A}$, la corriente inicial dada, y $v = 61 - 11 = 50\,\text{V}$.
