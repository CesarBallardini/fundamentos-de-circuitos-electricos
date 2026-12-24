*Planteo.*
En la figura 10.84, la fuente de $12\angle 64^\circ\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 20 Ω; de $A$ sale la reactancia de $-j15\,\Omega$ hasta el nodo $B$, del que baja el resistor de 8 Ω con $\mathbf{I}_x$ hacia abajo; de $B$ sale la reactancia de $j16\,\Omega$ hasta el nodo $C$, del que baja la de $-j25\,\Omega$; por arriba, el resistor de 10 Ω une $A$ con $C$.
Se piden las corrientes de malla $\mathbf{I}_1$ (izquierda), $\mathbf{I}_2$ (derecha) e $\mathbf{I}_3$ (arriba), en sentido horario, e $\mathbf{I}_x$.

*Ecuaciones.*
La reactancia de $-j15\,\Omega$ es compartida por las mallas 1 y 3, la de $j16\,\Omega$ por las 2 y 3, y el resistor de 8 Ω por las 1 y 2:

$$
\begin{aligned}
(20 - j15 + 8)\,\mathbf{I}_1 - 8\,\mathbf{I}_2 + j15\,\mathbf{I}_3 &= 12\angle 64^\circ \\
-8\,\mathbf{I}_1 + (8 + j16 - j25)\,\mathbf{I}_2 - j16\,\mathbf{I}_3 &= 0 \\
j15\,\mathbf{I}_1 - j16\,\mathbf{I}_2 + (10 - j15 + j16)\,\mathbf{I}_3 &= 0
\end{aligned}
$$

con $12\angle 64^\circ = 5.26045 + j10.7855\,\text{V}$.
La matriz es simétrica: $28 - j15$, $8 - j9$ y $10 + j1$ en la diagonal.

*Solución.*
El determinante vale $5750 - j9560$, y

$$
\mathbf{I}_1 = -0.127983 + j0.359328 = 0.381439\angle 109.605^\circ\,\text{A}
$$

$$
\mathbf{I}_2 = -0.194561 + j0.284078 = 0.344317\angle 124.407^\circ\,\text{A}
$$

$$
\mathbf{I}_3 = 0.0718159 - j0.126505 = 0.145468\angle -60.4168^\circ\,\text{A}
$$

$$
\mathbf{I}_x = \mathbf{I}_1 - \mathbf{I}_2 = 0.0665781 + j0.0752494 = 0.100475\angle 48.4987^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en $A$, $B$ y $C$: da $\mathbf{V}_A = 7.82011 + j3.59898$, $\mathbf{V}_B = 0.532625 + j0.601996$ y $\mathbf{V}_C = 7.10195 + j4.86403\,\text{V}$, y $\mathbf{V}_B/8 = 0.0665781 + j0.0752494\,\text{A} = \mathbf{I}_x$.
También $(12\angle 64^\circ - \mathbf{V}_A)/20 = \mathbf{I}_1$ y $\mathbf{V}_C/(-j25) = \mathbf{I}_2$.
La netlist de la caja simula el circuito y da las mismas corrientes.
