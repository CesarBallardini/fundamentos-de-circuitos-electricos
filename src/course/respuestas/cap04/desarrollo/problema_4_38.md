*Planteo.*
Errata del enunciado: nombra una carga RL que la figura no tiene; la carga es el 10 Ω, sobre el que está $V_o$.
La fuente de 3 A sube hasta el nodo $L$, del que baja el resistor de 16 Ω y sale el de 4 Ω hacia el nodo central $M$.
De $M$ baja el resistor de 5 Ω con la fuente de 12 V (con el $+$ arriba) y sale el de 1 Ω hacia el resistor de 10 Ω, que baja a la línea inferior con $V_o$ y el $+$ arriba.
Se retira el resistor de 10 Ω y se calcula el equivalente de Thevenin entre sus extremos.

*Ecuaciones.*
Sin el resistor de 10 Ω no circula corriente por el de 1 Ω, así que $V_{Th} = v_M$.
La fuente de 3 A con 16 Ω en paralelo pasa a 48 V en serie con 16 Ω; con el de 4 Ω, 48 V en serie con 20 Ω hasta $M$.
LCK en $M$:

$$
\frac{v_M - 48}{20} + \frac{v_M - 12}{5} = 0
$$

Con las fuentes apagadas, desde los extremos del resistor de 10 Ω se ve el de 1 Ω en serie con el paralelo de 5 Ω y $4 + 16 = 20\,\Omega$:

$$
R_{Th} = 1 + 5 \parallel 20
$$

*Solución.*
$0.25\, v_M = 2.4 + 2.4 = 4.8$, así que $V_{Th} = 19.2\,\text{V}$, y $R_{Th} = 1 + 4 = 5\,\Omega$.
Con el resistor de 10 Ω de vuelta, el divisor de tensión da

$$
V_o = 19.2 \cdot \frac{10}{5 + 10} = 12.8\,\text{V}
$$

*Verificación.*
Por análisis nodal en el circuito completo, con el resistor de 1 Ω y el de 10 Ω en serie (11 Ω) desde $M$, la LCK en $L$ y en $M$ es

$$
\begin{aligned}
\frac{v_L}{16} + \frac{v_L - v_M}{4} &= 3 \\
\frac{v_M - v_L}{4} + \frac{v_M - 12}{5} + \frac{v_M}{11} &= 0
\end{aligned}
$$

La solución es $v_L = 20.864\,\text{V}$ y $v_M = 14.08\,\text{V}$, y $V_o = 14.08 \cdot 10/11 = 12.8\,\text{V}$.
