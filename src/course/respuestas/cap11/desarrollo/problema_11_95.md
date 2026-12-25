*Planteo.*
En la figura 11.98 b), el amplificador es la fuente $v_s$ con su resistencia de 10 Ω; el capacitor de acople de 40 nF lo une al altavoz, modelado como 4 Ω en serie con 80 mH.
Se piden la frecuencia a la que el altavoz recibe la potencia máxima y esa potencia con $V_s = 4.6\,\text{V}$ rms.
Las resistencias son fijas, así que no se puede elegir una carga conjugada: sólo cambia la frecuencia.

*Ecuaciones.*
Todo está en serie; la corriente y la potencia del resistor de 4 Ω son

$$
I_{rms} = \frac{V_s}{\left|14 + j\left(\omega L - \dfrac{1}{\omega C}\right)\right|},
\qquad
P = I_{rms}^2 \cdot 4 = \frac{4V_s^2}{14^2 + \left(\omega L - \dfrac{1}{\omega C}\right)^2}
$$

$P$ es máxima cuando el denominador es mínimo, es decir, cuando la reactancia se anula: $\omega_0 = 1/\sqrt{LC}$.

*Solución.*
a)

$$
\omega_0 = \frac{1}{\sqrt{0.08 \cdot 40 \times 10^{-9}}} = 17677.7\,\text{rad/s},
\qquad
f_0 = \frac{\omega_0}{2\pi} = 2813.49\,\text{Hz}
$$

b) En resonancia $I_{rms} = 4.6/14 = 0.328571\,\text{A}$ y

$$
P = 0.328571^2 \cdot 4 = 0.431837\,\text{W}
$$

*Verificación.*
Al 1 % de $f_0$, por debajo y por encima, la potencia cae a 84.29 mW y 85.66 mW: el circuito tiene un factor de calidad $\omega_0 L/14 = 101.015$ y el máximo es agudo.
La resistencia interna de 10 Ω disipa $0.328571^2 \cdot 10 = 1.07959\,\text{W}$, más que el altavoz: con resistencias fijas, la potencia máxima posible no es la de una carga adaptada.
La netlist de la caja barre la frecuencia alrededor de $f_0$ y da la misma frecuencia (la corriente en fase con la fuente) y la misma potencia máxima.
