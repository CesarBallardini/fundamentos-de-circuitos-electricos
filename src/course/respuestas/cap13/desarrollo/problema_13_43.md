*Planteo.*
En la figura 13.108, la fuente de $2\angle 0^\circ\,\text{A}$ (flecha hacia arriba) y el resistor de 10 Ω están en paralelo con el primario de un transformador ideal 1:4, con $\mathbf{V}_1$ ($+$ en el punto, arriba).
Del otro lado, el resistor de 12 Ω y la fuente de $1\angle 0^\circ\,\text{A}$ (flecha hacia arriba) están en paralelo con el secundario, con $\mathbf{V}_2$ ($+$ en el punto, arriba).
Se piden $\mathbf{V}_1$ y $\mathbf{V}_2$.

*Ecuaciones.*
Con $n = 4$ y los dos $+$ en los puntos, $\mathbf{V}_2 = 4\mathbf{V}_1$.
Sea $\mathbf{I}_1$ la corriente que entra al primario por su punto e $\mathbf{I}_2$ la que sale del secundario por el suyo: $\mathbf{I}_1 = n\,\mathbf{I}_2 = 4\,\mathbf{I}_2$.
Las LCK en los nodos superiores de los dos lados son

$$
2 = \frac{\mathbf{V}_1}{10} + \mathbf{I}_1,
\qquad
1 + \mathbf{I}_2 = \frac{\mathbf{V}_2}{12}
$$

*Solución.*
De la segunda, $\mathbf{I}_2 = 4\mathbf{V}_1/12 - 1 = \mathbf{V}_1/3 - 1$, y en la primera:

$$
2 = \frac{\mathbf{V}_1}{10} + \frac{4\mathbf{V}_1}{3} - 4
\quad\Rightarrow\quad
\mathbf{V}_1 = \frac{6}{1.43333} = 4.18605\angle 0^\circ\,\text{V}
$$

$$
\mathbf{V}_2 = 4\mathbf{V}_1 = 16.7442\angle 0^\circ\,\text{V}
$$

con $\mathbf{I}_2 = 0.395349\,\text{A}$ e $\mathbf{I}_1 = 1.5814\,\text{A}$.

*Verificación.*
Reflejando el secundario al primario: el resistor de 12 Ω pasa como $12/n^2 = 0.75\,\Omega$ y la fuente de 1 A como $n \cdot 1 = 4\,\text{A}$ en el mismo sentido; el primario recibe $2 + 4 = 6\,\text{A}$ sobre $10 \parallel 0.75 = 0.697674\,\Omega$, y $\mathbf{V}_1 = 6 \cdot 0.697674 = 4.18605\,\text{V}$.
Balance de potencia: las fuentes entregan $2 \cdot 4.18605 + 1 \cdot 16.7442 = 25.1163$, y los resistores absorben $4.18605^2/10 + 16.7442^2/12 = 1.7523 + 23.364 = 25.1163$; el transformador pasa $\mathbf{V}_1\mathbf{I}_1 = \mathbf{V}_2\mathbf{I}_2 = 6.61979$ de un lado al otro.
La netlist de la caja simula el circuito y da las mismas tensiones.
