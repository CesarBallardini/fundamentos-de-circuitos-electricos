*Planteo.*
En la figura 10.78, la fuente $v_{s1} = 120\cos(100t + 90^\circ)\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 20 Ω; de $A$ baja el inductor de 300 mH y sale el de 400 mH hasta el nodo $B$, del que baja el capacitor de 50 µF con $v_o$ ($+$ arriba).
De $B$ salen el inductor de 200 mH y el resistor de 10 Ω hasta la fuente $v_{s2} = 80\cos 100t\,\text{V}$ ($+$ arriba).
Se pide aplicar el análisis de lazos.
Errata del enunciado: el enunciado no nombra la incógnita; se calcula $v_o$, la tensión que marca la figura.

*Ecuaciones.*
Con $\omega = 100\,\text{rad/s}$: $\mathbf{V}_{s1} = 120\angle 90^\circ = j120\,\text{V}$, $\mathbf{V}_{s2} = 80\angle 0^\circ\,\text{V}$, y los elementos valen $j30$, $j40$, $-j200$ y $j20\,\Omega$.
Tres lazos en sentido horario: el 1 con la fuente, los 20 Ω y $j30\,\Omega$; el 2 con $j30$, $j40$ y $-j200\,\Omega$; el 3 con $-j200$, $j20$, los 10 Ω y la fuente de la derecha, en la que entra por el $+$:

$$
\begin{bmatrix} 20 + j30 & -j30 & 0 \\ -j30 & -j130 & j200 \\ 0 & j200 & 10 - j180 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} j120 \\ 0 \\ -80 \end{bmatrix}
$$

donde $-j130 = j30 + j40 - j200$ y $10 - j180 = -j200 + j20 + 10$.

*Solución.*
El determinante vale $380\,000 + j310\,000$, y

$$
\mathbf{I}_1 = 2.05572 + j3.56507\,\text{A},
\qquad
\mathbf{I}_2 = 0.432432 + j2.19459\,\text{A},
\qquad
\mathbf{I}_3 = 0.589439 + j1.96125\,\text{A}
$$

El capacitor lleva $\mathbf{I}_2 - \mathbf{I}_3$ hacia abajo:

$$
\mathbf{V}_o = -j200\,(\mathbf{I}_2 - \mathbf{I}_3) = 46.6694 + j31.4012 = 56.2501\angle 33.9344^\circ\,\text{V},
\qquad
v_o(t) = 56.25\cos(100t + 33.93^\circ)\,\text{V}
$$

*Verificación.*
Análisis nodal en $A$ y $B$, con la rama de la derecha transformada en una fuente de corriente $80/(10 + j20) = 1.6 - j3.2\,\text{A}$ en paralelo con $10 + j20\,\Omega$:

$$
\begin{bmatrix} 0.05 - j0.0583333 & j0.025 \\ j0.025 & 0.02 - j0.06 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_A \\ \mathbf{V}_B \end{bmatrix}
=
\begin{bmatrix} j6 \\ 1.6 - j3.2 \end{bmatrix}
$$

da $\mathbf{V}_A = -41.1143 + j48.6985\,\text{V}$ y $\mathbf{V}_B = 46.6694 + j31.4012\,\text{V} = \mathbf{V}_o$.
La netlist de la caja simula el circuito a 100 rad/s y da el mismo fasor.
