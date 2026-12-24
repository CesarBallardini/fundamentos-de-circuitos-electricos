*Planteo.*
En la figura 9.78, los terminales están a la derecha; el de arriba es el nodo $r$ y el de abajo, la referencia 0.
En el cruce del lado derecho (el cable del resistor de 2 Ω con la vertical que une $j4\,\Omega$ y $-j2\,\Omega$) se lee una unión: es el nodo $r$.
Se llaman $l$ al nodo de arriba del resistor de 1 Ω y $m$ al de arriba de la reactancia de $j2\,\Omega$.
Las ramas son: $r$–$l$, $j4\,\Omega$; $l$–0, 1 Ω; $l$–$m$, $-j1\,\Omega$; $m$–0, $j2\,\Omega$; $m$–$r$, 2 Ω, y $r$–0, $-j2\,\Omega$.
Se pide $\mathbf{Z}_{\text{eq}}$.

*Ecuaciones.*
El triángulo $r$–$l$–$m$ ($\mathbf{Z}_{rl} = j4$, $\mathbf{Z}_{lm} = -j1$, $\mathbf{Z}_{mr} = 2\,\Omega$) impide la reducción serie-paralelo; se reemplaza por una estrella con $\Sigma = j4 - j1 + 2 = 2 + j3\,\Omega$:

$$
\mathbf{Z}_r = \frac{\mathbf{Z}_{rl}\mathbf{Z}_{mr}}{\Sigma},
\qquad
\mathbf{Z}_l = \frac{\mathbf{Z}_{rl}\mathbf{Z}_{lm}}{\Sigma},
\qquad
\mathbf{Z}_m = \frac{\mathbf{Z}_{lm}\mathbf{Z}_{mr}}{\Sigma}
$$

Entonces, entre $r$ y 0, $\mathbf{Z}_{\text{eq}} = \left[\mathbf{Z}_r + (\mathbf{Z}_l + 1) \parallel (\mathbf{Z}_m + j2)\right] \parallel (-j2)$.

*Solución.*

$$
\mathbf{Z}_r = \frac{j8}{2 + j3} = 1.84615 + j1.23077\,\Omega,
\qquad
\mathbf{Z}_l = \frac{4}{2 + j3} = 0.615385 - j0.923077\,\Omega,
\qquad
\mathbf{Z}_m = \frac{-j2}{2 + j3} = -0.461538 - j0.307692\,\Omega
$$

$$
(1.61538 - j0.923077) \parallel (-0.461538 + j1.69231) = 1.75385 + j1.56923\,\Omega
$$

$$
\mathbf{Z}_r + 1.75385 + j1.56923 = 3.6 + j2.8\,\Omega,
\qquad
\mathbf{Z}_{\text{eq}} = (3.6 + j2.8) \parallel (-j2) = \frac{5.6 - j7.2}{3.6 + j0.8} = 1.05882 - j2.23529 = 2.47339\angle -64.6538^\circ\,\Omega
$$

*Verificación.*
Análisis nodal con 1 A inyectado en $r$:

$$
\begin{bmatrix}
\tfrac{1}{j4} + \tfrac{1}{2} + \tfrac{1}{-j2} & -\tfrac{1}{j4} & -\tfrac{1}{2} \\
-\tfrac{1}{j4} & \tfrac{1}{j4} + 1 + \tfrac{1}{-j1} & -\tfrac{1}{-j1} \\
-\tfrac{1}{2} & -\tfrac{1}{-j1} & \tfrac{1}{-j1} + \tfrac{1}{j2} + \tfrac{1}{2}
\end{bmatrix}
\begin{bmatrix} \mathbf{V}_r \\ \mathbf{V}_l \\ \mathbf{V}_m \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}
$$

da $\mathbf{V}_r = 1.05882 - j2.23529\,\text{V}$ (es decir, $(18 - j38)/17$), $\mathbf{V}_l = 0.588235 - j0.352941\,\text{V}$ y $\mathbf{V}_m = 0.352941 - j1.41176\,\text{V}$: la tensión de $r$ en volts es $\mathbf{Z}_{\text{eq}}$ en ohms.
La netlist de la caja simula la red a 1 rad/s con la misma fuente de prueba y da la misma impedancia.
