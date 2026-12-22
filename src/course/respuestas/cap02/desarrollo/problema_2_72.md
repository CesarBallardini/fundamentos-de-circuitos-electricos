*Planteo.*
La fuente de 10 V alimenta el nodo $V_o$ a través de un resistor de 1 Ω.
Desde $V_o$ salen dos caminos de dos resistores de 1 Ω hasta el nodo de la derecha, que está unido a tierra; se llaman $P$ y $Q$ a los puntos medios de los caminos superior e inferior, unidos por el resistor de 2 Ω.
Se pide $V_o$, respecto de tierra.

*Ecuaciones.*
Los dos caminos son iguales, así que $P$ y $Q$ quedan a la misma tensión y por el de 2 Ω no circula corriente (puente simétrico).
Sin él quedan dos ramas de $1 + 1 = 2\,\Omega$ en paralelo, y el divisor de tensión con el resistor de 1 Ω de la fuente:

$$
R_\text{p} = 2 \parallel 2 = 1\,\Omega,
\qquad
V_o = 10 \cdot \frac{R_\text{p}}{1 + R_\text{p}}
$$

*Solución.*

$$
V_o = 10 \cdot \frac{1}{2} = 5\,\text{V}
$$

*Verificación.*
Análisis nodal en $V_o$, $P$ y $Q$ con el resistor de 2 Ω incluido: con $V_o = 5\,\text{V}$ y $v_P = v_Q = 2.5\,\text{V}$, la LCK en $P$ da $(2.5 - 5)/1 + (2.5 - 0)/1 + (2.5 - 2.5)/2 = 0$, y lo mismo en $Q$.
En $V_o$ llegan $(10 - 5)/1 = 5\,\text{A}$ desde la fuente y salen $2.5 + 2.5 = 5\,\text{A}$ hacia $P$ y $Q$.
