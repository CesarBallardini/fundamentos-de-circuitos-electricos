*Planteo.*
Entre el conductor superior $T$ y la línea inferior hay tres ramas en paralelo: el resistor de 10 Ω con la fuente de 50 V, el de 12 Ω con la fuente de 30 V (las dos con el $+$ arriba) y el de 40 Ω; $i$ baja por el de 12 Ω.
Se retira el resistor de 12 Ω y se calcula el equivalente de Thevenin entre sus extremos: $T$ y el terminal $+$ de la fuente de 30 V, que se llama $q$ y queda fijo en 30 V.

*Ecuaciones.*
Sin el resistor de 12 Ω, $T$ es el punto medio de un divisor de tensión, y $V_{Th} = v_T - v_q$:

$$
v_T = 50 \cdot \frac{40}{10 + 40},
\qquad
V_{Th} = v_T - 30
$$

Con las dos fuentes en cortocircuito, entre $T$ y $q$ quedan en paralelo el resistor de 10 Ω y el de 40 Ω:

$$
R_{Th} = 10 \parallel 40
$$

*Solución.*
$v_T = 40\,\text{V}$, así que $V_{Th} = 10\,\text{V}$, y $R_{Th} = 8\,\Omega$.
Con el resistor de 12 Ω de vuelta:

$$
i = \frac{V_{Th}}{R_{Th} + 12} = \frac{10}{20} = 0.5\,\text{A}
$$

*Verificación.*
Por análisis nodal en el circuito completo, la LCK en $T$ es $(v_T - 50)/10 + (v_T - 30)/12 + v_T/40 = 0$; multiplicada por 120, $25\, v_T = 900$ y $v_T = 36\,\text{V}$.
Entonces $i = (36 - 30)/12 = 0.5\,\text{A}$.
