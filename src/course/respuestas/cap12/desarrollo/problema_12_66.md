*Planteo.*
En la figura 12.71, una red de cuatro hilos de 208 V de línea con tensiones balanceadas alimenta una estrella resistiva con $48\,\Omega$ en la línea 1, $40\,\Omega$ en la 2 y $60\,\Omega$ en la 3, y centro $n$ unido al neutro.
Tres wattímetros $W_1$, $W_2$, $W_3$ miden la corriente de cada línea y la tensión de esa línea al neutro.
Se piden a) la tensión al neutro, b) las corrientes $\mathbf{I}_1$, $\mathbf{I}_2$, $\mathbf{I}_3$ e $\mathbf{I}_n$, c) las lecturas y d) la potencia total.

*Ecuaciones.*
El neutro pone cada resistor bajo la tensión de fase, $V_p = V_L/\sqrt{3}$; con secuencia abc y $\mathbf{V}_{1n} = V_p\angle 0^\circ$, cada corriente es la ley de Ohm de su fase, y la flecha de $\mathbf{I}_n$ apunta hacia la carga:

$$
\mathbf{I}_k = \frac{\mathbf{V}_{kn}}{R_k}, \qquad \mathbf{I}_n = -(\mathbf{I}_1 + \mathbf{I}_2 + \mathbf{I}_3), \qquad W_k = \text{Re}(\mathbf{V}_{kn}\mathbf{I}_k^*) = \frac{V_p^2}{R_k}
$$

*Solución.*
a) $V_p = 208/\sqrt{3} = 120.089\,\text{V}$.

b) Las corrientes son

$$
\mathbf{I}_1 = 2.50185\angle 0^\circ\,\text{A}, \qquad \mathbf{I}_2 = 3.00222\angle -120^\circ\,\text{A}, \qquad \mathbf{I}_3 = 2.00148\angle 120^\circ\,\text{A}
$$

$$
\mathbf{I}_n = -(2.50185 - 1.50111 - j2.6 - 1.00074 + j1.73333) = j0.866667\,\text{A}
$$

c) $W_1 = 120.089^2/48 = 300.444\,\text{W}$, $W_2 = 120.089^2/40 = 360.533\,\text{W}$ y $W_3 = 120.089^2/60 = 240.356\,\text{W}$.

d) $P = W_1 + W_2 + W_3 = 901.333\,\text{W}$.

*Verificación.*
Potencia total de otra forma: $P = (V_L^2/3)(1/48 + 1/40 + 1/60) = (208^2/3) \cdot 0.0625 = 901.333\,\text{W}$; cada lectura es también $|\mathbf{I}_k|^2R_k$, por ejemplo $2.50185^2 \cdot 48 = 300.444\,\text{W}$.
Con una carga balanceada la corriente del neutro sería nula; aquí la desigualdad de las tres corrientes deja $0.866667\,\text{A}$.
La netlist de la caja simula la red de cuatro hilos.
