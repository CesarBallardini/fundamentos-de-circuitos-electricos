*Planteo.*
Desde los terminales de la izquierda se encuentra el resistor de 30 Ω en serie hasta el nodo $A$; de $A$ baja el de 60 Ω al conductor inferior y sube el de 10 Ω, que por el conductor superior llega al resistor $R$.
$R$ termina en el conductor superior de un grupo de tres resistores de 12 Ω en paralelo, cuyo conductor inferior baja al conductor inferior del circuito.
Así, entre $A$ y el conductor inferior hay dos ramas: el de 60 Ω, y la serie de 10 Ω, $R$ y el paralelo de los tres de 12 Ω.
Se pide el valor de $R$ que hace $R_\text{eq} = 50\,\Omega$.

*Ecuaciones.*
El paralelo de tres resistores iguales vale $12/3 = 4\,\Omega$, y la condición es

$$
30 + 60 \parallel (R + 10 + 4) = 50
\quad\Rightarrow\quad
\frac{60\,(R + 14)}{R + 74} = 20
$$

*Solución.*
Al multiplicar por $R + 74$: $60R + 840 = 20R + 1480$, es decir $40R = 640$:

$$
R = 16\,\Omega
$$

*Verificación.*
Con $R = 16\,\Omega$ la rama de la derecha vale $10 + 16 + 4 = 30\,\Omega$; en paralelo con 60 Ω da $60 \cdot 30/90 = 20\,\Omega$, y con los 30 Ω en serie, $R_\text{eq} = 50\,\Omega$.
Límites: con $R = 0$ resultaría $R_\text{eq} = 30 + 60 \parallel 14 = 41.35\,\Omega$, y con $R \to \infty$, $30 + 60 = 90\,\Omega$; el valor pedido, 50 Ω, está entre los dos, así que la solución positiva existe y es única.
