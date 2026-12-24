*Planteo.*
En la figura 9.77, el terminal de arriba, $x$, llega a un marco del que bajan, a la izquierda, el resistor de 10 Ω con la reactancia de $j15\,\Omega$ hasta un nodo $m$, y a la derecha la reactancia de $-j10\,\Omega$ hasta un nodo $n$.
El resistor de 5 Ω une $m$ con $n$; de $m$ baja el resistor de 2 Ω y de $n$ la rama del resistor de 8 Ω con la reactancia de $-j5\,\Omega$, las dos al terminal de abajo, $g$.
Se pide $\mathbf{Z}_{\text{eq}}$ entre $x$ y $g$.

*Ecuaciones.*
La red es un puente (el resistor de 5 Ω no deja reducirla en serie y paralelo).
Se reemplaza el triángulo $x$–$m$–$n$, con $\mathbf{Z}_{xm} = 10 + j15$, $\mathbf{Z}_{xn} = -j10$ y $\mathbf{Z}_{mn} = 5\,\Omega$, por una estrella:

$$
\mathbf{Z}_x = \frac{\mathbf{Z}_{xm}\mathbf{Z}_{xn}}{\Sigma},
\qquad
\mathbf{Z}_m = \frac{\mathbf{Z}_{xm}\mathbf{Z}_{mn}}{\Sigma},
\qquad
\mathbf{Z}_n = \frac{\mathbf{Z}_{xn}\mathbf{Z}_{mn}}{\Sigma},
\qquad
\Sigma = 15 + j5\,\Omega
$$

y entonces $\mathbf{Z}_{\text{eq}} = \mathbf{Z}_x + (\mathbf{Z}_m + 2) \parallel (\mathbf{Z}_n + 8 - j5)$.

*Solución.*

$$
\mathbf{Z}_x = \frac{150 - j100}{15 + j5} = 7 - j9\,\Omega,
\qquad
\mathbf{Z}_m = \frac{50 + j75}{15 + j5} = 4.5 + j3.5\,\Omega,
\qquad
\mathbf{Z}_n = \frac{-j50}{15 + j5} = -1 - j3\,\Omega
$$

$$
(6.5 + j3.5) \parallel (7 - j8) = \frac{73.5 - j27.5}{13.5 - j4.5} = 5.51111 - j0.2\,\Omega
$$

$$
\mathbf{Z}_{\text{eq}} = 7 - j9 + 5.51111 - j0.2 = 12.5111 - j9.2 = 15.5296\angle -36.3288^\circ\,\Omega
$$

La rama $\mathbf{Z}_n$ de la estrella tiene parte real negativa: es sólo un paso de cálculo, y el resultado final tiene parte real positiva, como corresponde a una red pasiva.

*Verificación.*
Análisis nodal con 1 A inyectado en $x$ y $g$ como referencia:

$$
\begin{bmatrix}
\tfrac{1}{10 + j15} + \tfrac{1}{-j10} & -\tfrac{1}{10 + j15} & -\tfrac{1}{-j10} \\
-\tfrac{1}{10 + j15} & \tfrac{1}{10 + j15} + \tfrac{1}{5} + \tfrac{1}{2} & -\tfrac{1}{5} \\
-\tfrac{1}{-j10} & -\tfrac{1}{5} & \tfrac{1}{-j10} + \tfrac{1}{5} + \tfrac{1}{8 - j5}
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_x \\ \mathbf{V}_m \\ \mathbf{V}_n \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}
$$

da $\mathbf{V}_x = 12.5111 - j9.2\,\text{V}$, $\mathbf{V}_m = 1.28889 - j0.755556\,\text{V}$ y $\mathbf{V}_n = 4.73333 + j1.24444\,\text{V}$; la tensión de $x$ en volts es $\mathbf{Z}_{\text{eq}}$ en ohms.
La netlist de la caja simula la red a 1 rad/s con la misma fuente de prueba y da la misma impedancia.
