*Planteo.*
En la figura 10.73, la fuente $10\cos 2t\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 4 Ω; de $A$ baja el capacitor de 0.25 F, con $i_o$ hacia abajo, y sale el inductor de 2 H hasta la fuente $6\operatorname{sen} 2t\,\text{V}$ de la derecha ($+$ arriba).
Se pide $i_o$ con el análisis de lazos.

*Ecuaciones.*
Con $\omega = 2\,\text{rad/s}$ y referencia coseno, las fuentes son $10\angle 0^\circ\,\text{V}$ y $6\angle -90^\circ = -j6\,\text{V}$; el capacitor vale $1/(j2 \cdot 0.25) = -j2\,\Omega$ y el inductor $j4\,\Omega$.
Con las corrientes de lazo $\mathbf{I}_1$ (izquierda) e $\mathbf{I}_2$ (derecha) en sentido horario, el capacitor lleva $\mathbf{I}_o = \mathbf{I}_1 - \mathbf{I}_2$ hacia abajo.
El lazo 2 entra en la fuente de la derecha por el $+$, que cuenta como una caída:

$$
(4 - j2)\,\mathbf{I}_1 + j2\,\mathbf{I}_2 = 10,
\qquad
j2\,\mathbf{I}_1 + (-j2 + j4)\,\mathbf{I}_2 = -(-j6) = j6
$$

*Solución.*
El determinante vale $(4 - j2)(j2) - (j2)^2 = 8 + j8$, y

$$
\mathbf{I}_1 = \frac{10 \cdot j2 - j2 \cdot j6}{8 + j8} = 2 + j0.5\,\text{A},
\qquad
\mathbf{I}_2 = \frac{(4 - j2)\,j6 - j2 \cdot 10}{8 + j8} = 1 - j0.5\,\text{A}
$$

$$
\mathbf{I}_o = \mathbf{I}_1 - \mathbf{I}_2 = 1 + j1 = 1.41421\angle 45^\circ\,\text{A},
\qquad
i_o(t) = 1.414\cos(2t + 45^\circ)\,\text{A}
$$

*Verificación.*
Análisis nodal en $A$: $(10 - \mathbf{V}_A)/4 = \mathbf{V}_A/(-j2) + (\mathbf{V}_A + j6)/(j4)$; como $j6/(j4) = 1.5\,\text{A}$, queda $\mathbf{V}_A(0.25 + j0.5 - j0.25) = 2.5 - 1.5 = 1$, de donde $\mathbf{V}_A = 1/(0.25 + j0.25) = 2 - j2\,\text{V}$ e $\mathbf{I}_o = \mathbf{V}_A/(-j2) = 1 + j1\,\text{A}$.
La netlist de la caja simula el circuito a 2 rad/s y da el mismo fasor.
