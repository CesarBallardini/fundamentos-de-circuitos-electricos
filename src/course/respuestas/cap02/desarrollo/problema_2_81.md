*Planteo.*
La fuente $V_s$ alimenta, a través de $R_1$, el resistor $R_2$ en paralelo con la carga fija de 5 kΩ, sobre la que se mide $V_o$ (terminal $+$ arriba).
Se piden $R_1$ y $R_2$ para que $V_o/V_s = 0.05$ y la resistencia que ve la fuente sea $R_\text{eq} = 40\,\text{k}\Omega$.

*Ecuaciones.*
Con $R_p = R_2 \parallel 5\,\text{k}\Omega$, la resistencia de entrada y el divisor de tensión son

$$
R_\text{eq} = R_1 + R_p,
\qquad
\frac{V_o}{V_s} = \frac{R_p}{R_1 + R_p} = \frac{R_p}{R_\text{eq}}
$$

*Solución.*
Las dos condiciones dan $R_p = 0.05 \cdot 40 = 2\,\text{k}\Omega$ y $R_1 = 40 - 2 = 38\,\text{k}\Omega$.
$R_2$ se obtiene del paralelo con la carga:

$$
\frac{1}{R_2} = \frac{1}{2} - \frac{1}{5} = 0.3\,\text{mS}
\quad\Rightarrow\quad
R_2 = 3.333\,\text{k}\Omega
$$

*Verificación.*
$3.333 \parallel 5 = 16.667/8.333 = 2\,\text{k}\Omega$, así que $R_\text{eq} = 38 + 2 = 40\,\text{k}\Omega$ y $V_o/V_s = 2/40 = 0.05$.
Con $V_s = 1\,\text{V}$, por $R_1$ circulan $1/40 = 0.025\,\text{mA}$; $V_o = 0.05\,\text{V}$, y por $R_2$ y la carga bajan $0.05/3.333 = 0.015\,\text{mA}$ y $0.05/5 = 0.010\,\text{mA}$, que suman los 0.025 mA (LCK).
