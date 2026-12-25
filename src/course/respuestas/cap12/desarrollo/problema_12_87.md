*Planteo.*
En la figura 12.78, un sistema monofásico de tres hilos tiene dos fuentes $\mathbf{V}_s = 115\angle 0^\circ\,\text{V}$ a 60 Hz en serie; el hilo superior y el inferior tienen $1\,\Omega$ y el neutro $2\,\Omega$.
La carga es $20\,\Omega$ entre el hilo superior y el neutro, $30\,\Omega$ entre el neutro y el inferior, y $15\,\Omega$ con 50 mH entre los hilos extremos.
Se piden la corriente del neutro y la potencia compleja que entrega cada fuente.

*Ecuaciones.*
Con $\omega = 376.991\,\text{rad/s}$, la rama entre los extremos vale $\mathbf{Z}_3 = 15 + j18.8496\,\Omega$.
Con el punto medio de las fuentes como referencia, los bornes extremos están a $+115$ y $-115\,\text{V}$; las incógnitas son las tensiones de los nodos de la carga, $V_1$ (superior), $V_2$ (neutro) y $V_3$ (inferior):

$$
\begin{aligned}
(V_1 - 115) + \frac{V_1 - V_2}{20} + \frac{V_1 - V_3}{\mathbf{Z}_3} &= 0 \\
\frac{V_2}{2} + \frac{V_2 - V_1}{20} + \frac{V_2 - V_3}{30} &= 0 \\
(V_3 + 115) + \frac{V_3 - V_2}{30} + \frac{V_3 - V_1}{\mathbf{Z}_3} &= 0
\end{aligned}
$$

La corriente que sale del + de la fuente superior es $\mathbf{I}_1 = 115 - V_1$, la que vuelve al − de la inferior es $\mathbf{I}_2 = V_3 + 115$, y cada fuente entrega $\mathbf{S} = 115\,\mathbf{I}^*$.

*Solución.*
El sistema da $V_1 = 104.114 + j6.18777\,\text{V}$, $V_2 = 2.89207 + j0.171883\,\text{V}$ y $V_3 = -105.56 - j6.27371\,\text{V}$.
La corriente del neutro, del punto medio de las fuentes hacia las cargas, es

$$
\mathbf{I}_n = -\frac{V_2}{2} = -1.44603 - j0.0859413 = 1.44858\angle -176.599^\circ\,\text{A}
$$

Con $\mathbf{I}_1 = 10.8857 - j6.18777\,\text{A}$ e $\mathbf{I}_2 = 9.43962 - j6.27371\,\text{A}$:

$$
\mathbf{S}_1 = 115\,\mathbf{I}_1^* = 1251.85 + j711.594\,\text{VA}, \qquad \mathbf{S}_2 = 115\,\mathbf{I}_2^* = 1085.56 + j721.477\,\text{VA}
$$

*Verificación.*
LCK: $\mathbf{I}_1 + \mathbf{I}_n = \mathbf{I}_2$, lo que entra por el hilo superior y el neutro sale por el inferior.
Balance de potencia: las dos fuentes entregan $2337.41 + j1433.07\,\text{VA}$; los hilos disipan 289.449 W y las cargas absorben $2047.96 + j1433.07\,\text{VA}$.
La netlist de la caja simula el sistema a 60 Hz.
