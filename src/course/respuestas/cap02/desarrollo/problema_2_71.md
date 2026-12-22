*Planteo.*
El modelo del panel fotovoltaico es la fuente $V_s = 30\,\text{V}$ con $R_1 = 20\,\Omega$ en serie, y alimenta la carga $R_L$.
La corriente de la carga es $i_L = 1\,\text{A}$, hacia abajo por $R_L$; se pide $R_L$.

*Ecuaciones.*
Hay una sola malla; la LTK con la ley de Ohm da

$$
V_s = (R_1 + R_L)\,i_L
\quad\Rightarrow\quad
R_L = \frac{V_s}{i_L} - R_1
$$

*Solución.*

$$
R_L = \frac{30}{1} - 20 = 10\,\Omega
$$

*Verificación.*
Con $R_L = 10\,\Omega$, $i_L = 30/(20 + 10) = 1\,\text{A}$.
Balance de potencia: la fuente entrega $30 \cdot 1 = 30\,\text{W}$; $R_1$ absorbe $20 \cdot 1^2 = 20\,\text{W}$ y la carga $10 \cdot 1^2 = 10\,\text{W}$, con 10 V en sus terminales.
