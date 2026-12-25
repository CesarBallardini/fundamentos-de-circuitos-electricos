*Planteo.*
En el esquema, un sistema trifásico balanceado de 202 V eficaces de línea (secuencia abc) alimenta sin impedancia de línea una delta con $\mathbf{Z}_p = 25\angle 60^\circ\,\Omega$ por rama.
Se piden a) la corriente de línea y b) la potencia total, medida con dos wattímetros: $W_1$ en la línea A y $W_2$ en la línea C, con las bobinas de tensión referidas a la línea B.
Se toma $\mathbf{V}_{AB} = 202\angle 0^\circ\,\text{V}$ como referencia.

*Ecuaciones.*
Cada rama recibe una tensión de línea: $\mathbf{I}_{AB} = \mathbf{V}_{AB}/\mathbf{Z}_p$ e $\mathbf{I}_a = \sqrt{3}\,\mathbf{I}_{AB}\angle -30^\circ$.
Cada wattímetro lee la parte real del producto de su tensión por el conjugado de su corriente:

$$
W_1 = \operatorname{Re}(\mathbf{V}_{AB}\mathbf{I}_a^*) = V_LI_L\cos(\theta + 30^\circ), \qquad W_2 = \operatorname{Re}(\mathbf{V}_{CB}\mathbf{I}_c^*) = V_LI_L\cos(\theta - 30^\circ)
$$

con $\theta = 60^\circ$, el ángulo de la impedancia.

*Solución.*
a) $\mathbf{I}_{AB} = 202\angle 0^\circ/(25\angle 60^\circ) = 8.08\angle -60^\circ\,\text{A}$, así que

$$
\mathbf{I}_a = \sqrt{3} \cdot 8.08\angle -90^\circ = 13.995\angle -90^\circ\,\text{A}, \qquad I_L = 13.995\,\text{A}
$$

b) Con $\theta + 30^\circ = 90^\circ$, $W_1 = 0$; con $\mathbf{V}_{CB} = 202\angle 60^\circ\,\text{V}$ e $\mathbf{I}_c = 13.995\angle 30^\circ\,\text{A}$,

$$
W_2 = 202 \cdot 13.995 \cos 30^\circ = 2448.24\,\text{W}, \qquad P = W_1 + W_2 = 2448.24\,\text{W}
$$

*Verificación.*
Potencia en las ramas: $3 \cdot 8.08^2 \cdot \operatorname{Re}(25\angle 60^\circ) = 3 \cdot 65.2864 \cdot 12.5 = 2448.24\,\text{W}$, la suma de las dos lecturas.
La reactiva que da el método, $\sqrt{3}(W_2 - W_1) = 4240.48\,\text{var}$, coincide con $3 \cdot 8.08^2 \cdot 21.6506$.
La netlist de la caja simula la delta y calcula la lectura de $W_2$ y la suma.
