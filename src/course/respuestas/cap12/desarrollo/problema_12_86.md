*Planteo.*
En la figura 12.77, un sistema monofásico de tres hilos tiene dos fuentes de $120\angle 0^\circ\,\text{V}$ eficaces en serie, con el punto común $n$; cada hilo ($aA$, $nN$, $bB$) tiene $1\,\Omega$.
La carga es $24 - j2\,\Omega$ entre $A$ y $N$, y $15 + j4\,\Omega$ entre $N$ y $B$.
Se piden $\mathbf{I}_{aA}$, $\mathbf{I}_{bB}$ e $\mathbf{I}_{nN}$, cada una en el sentido de su subíndice.

*Ecuaciones.*
Con $n$ como referencia, $V_a = 120\,\text{V}$ y $V_b = -120\,\text{V}$; las incógnitas son $V_A$, $V_N$, $V_B$, y la LCK en cada nodo de la carga es

$$
\begin{aligned}
(V_A - 120) + \frac{V_A - V_N}{24 - j2} &= 0 \\
V_N + \frac{V_N - V_A}{24 - j2} + \frac{V_N - V_B}{15 + j4} &= 0 \\
(V_B + 120) + \frac{V_B - V_N}{15 + j4} &= 0
\end{aligned}
$$

Cada corriente es la caída en su hilo de $1\,\Omega$: $\mathbf{I}_{aA} = 120 - V_A$, $\mathbf{I}_{nN} = -V_N$, $\mathbf{I}_{bB} = -120 - V_B$.

*Solución.*
El sistema da $V_A = 115.141 - j0.311475\,\text{V}$, $V_N = -2.1042 + j1.93161\,\text{V}$ y $V_B = -113.037 - j1.62014\,\text{V}$:

$$
\mathbf{I}_{aA} = 4.85925 + j0.311475 = 4.86922\angle 3.66761^\circ\,\text{A}
$$

$$
\mathbf{I}_{bB} = -6.96345 + j1.62014 = 7.14944\angle 166.902^\circ\,\text{A}, \qquad \mathbf{I}_{nN} = 2.1042 - j1.93161 = 2.85636\angle -42.5513^\circ\,\text{A}
$$

*Verificación.*
Las tres corrientes suman cero, como exige la LCK en la carga.
La corriente de $24 - j2\,\Omega$, $(V_A - V_N)/(24 - j2)$, es $\mathbf{I}_{aA}$, y la de $15 + j4\,\Omega$ es $-\mathbf{I}_{bB}$.
Balance de potencia: las fuentes entregan $120\,\mathbf{I}_{aA}^* - 120\,\mathbf{I}_{bB}^* = 1418.72 + j157.039\,\text{VA}$; los hilos disipan 82.9826 W y las cargas absorben $1335.74 + j157.039\,\text{VA}$.
La netlist de la caja simula el sistema.
