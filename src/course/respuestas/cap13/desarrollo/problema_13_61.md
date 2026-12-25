*Planteo.*
En la figura 13.126, la fuente $24\angle 0^\circ\,\text{V}$ ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 2 Ω al primario de un transformador ideal 1:5, con el punto del primario arriba y el del secundario abajo; $\mathbf{V}_o$ es la tensión del secundario, con el $+$ arriba.
El secundario alimenta, por un resistor de 14 Ω, un resistor de 60 Ω en paralelo con el primario de un ideal 3:4 (punto del primario abajo, del secundario arriba), de cuyo secundario sale $\mathbf{I}_2$ hacia la carga de 160 Ω.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$ y $\mathbf{V}_o$.

*Ecuaciones.*
Las impedancias reflejadas no dependen de los puntos: con $n = 4/3$, la carga se ve como $160/(4/3)^2 = 90\,\Omega$; en paralelo con 60 Ω, más 14 Ω, y dividido por $5^2$:

$$
\mathbf{Z}_{ent} = 2 + \frac{14 + 60 \parallel 90}{25},
\qquad
\mathbf{I}_1 = \frac{24}{\mathbf{Z}_{ent}}
$$

Los signos sí dependen de los puntos.
En el primero, el $+$ del secundario en su punto (abajo) tiene $5\mathbf{V}_1$, así que $\mathbf{V}_o = -5\mathbf{V}_1$.
En el segundo, si $\mathbf{V}_a$ es la tensión del nodo superior del resistor de 60 Ω, el primario tiene $-\mathbf{V}_a$ con el $+$ en su punto (abajo), y la carga, con el $+$ arriba en el punto del secundario, $\tfrac{4}{3}(-\mathbf{V}_a)$.

*Solución.*
$60 \parallel 90 = 36\,\Omega$; $14 + 36 = 50\,\Omega$; reflejado, $2\,\Omega$; $\mathbf{Z}_{ent} = 4\,\Omega$:

$$
\mathbf{I}_1 = \frac{24}{4} = 6\,\text{A},
\qquad
\mathbf{V}_1 = 2 \cdot 6 = 12\,\text{V},
\qquad
\mathbf{V}_o = -5 \cdot 12 = -60\,\text{V} = 60\angle 180^\circ\,\text{V}
$$

La corriente que sale del secundario por su borne superior hacia los 14 Ω es $\mathbf{V}_1\mathbf{I}_1/\mathbf{V}_o = 72/(-60) = -1.2\,\text{A}$, y $\mathbf{V}_a = -60 - 14 \cdot (-1.2) = -43.2\,\text{V}$:

$$
\mathbf{V}_{160} = \tfrac{4}{3} \cdot 43.2 = 57.6\,\text{V},
\qquad
\mathbf{I}_2 = \frac{57.6}{160} = 0.36\angle 0^\circ\,\text{A}
$$

*Verificación.*
El nodo $a$ también resulta de la impedancia: $36 \cdot (-1.2) = -43.2\,\text{V}$.
Por el resistor de 60 Ω bajan $-0.72\,\text{A}$ y por el primario del segundo $-1.2 + 0.72 = -0.48\,\text{A}$, que entrega $(-43.2)(-0.48) = 20.736\,\text{W}$ a la carga: $160 \cdot 0.36^2 = 20.736\,\text{W}$.
Balance: la fuente entrega $24 \cdot 6 = 144\,\text{W}$ (si el fasor es eficaz), y $2 \cdot 6^2 + 14 \cdot 1.2^2 + 60 \cdot 0.72^2 + 20.736 = 72 + 20.16 + 31.104 + 20.736 = 144\,\text{W}$.
La netlist de la caja simula el circuito y da los mismos valores.
