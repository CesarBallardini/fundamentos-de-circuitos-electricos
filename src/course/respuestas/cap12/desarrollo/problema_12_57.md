*Planteo.*
En la figura 12.64, una fuente en estrella con $\mathbf{V}_a = 110\angle 0^\circ$, $\mathbf{V}_b = 110\angle -120^\circ$ y $\mathbf{V}_c = 110\angle 120^\circ\,\text{V}$ alimenta, sin neutro, una estrella desbalanceada de $80 + j50\,\Omega$ en la fase a, $20 + j30\,\Omega$ en la b y $60 - j40\,\Omega$ en la c.
Se piden las corrientes de línea $\mathbf{I}_a$, $\mathbf{I}_b$, $\mathbf{I}_c$.

*Ecuaciones.*
El centro $N$ de la carga flota; su tensión respecto del neutro $n$ de la fuente sale del teorema de Millman, y cada corriente, de la ley de Ohm en su rama:

$$
\mathbf{V}_{Nn} = \frac{\sum \mathbf{V}_k/\mathbf{Z}_k}{\sum 1/\mathbf{Z}_k}, \qquad \mathbf{I}_k = \frac{\mathbf{V}_k - \mathbf{V}_{Nn}}{\mathbf{Z}_k}
$$

*Solución.*
El numerador vale $-3.42317 - j0.138219\,\text{A}$ y el denominador $0.0359118 - j0.0210026\,\text{S}$:

$$
\mathbf{V}_{Nn} = -69.3503 - j44.4075 = 82.3498\angle -147.367^\circ\,\text{V}
$$

$$
\mathbf{I}_a = 1.95852\angle -18.0985^\circ\,\text{A}, \qquad \mathbf{I}_b = 1.46555\angle -130.552^\circ\,\text{A}, \qquad \mathbf{I}_c = 1.94707\angle 117.824^\circ\,\text{A}
$$

*Verificación.*
Las tres corrientes suman cero: $1.86162 - j0.608417 - 0.952811 - j1.11355 - 0.908807 + j1.72197 = 0$.
Balance de potencia: las fuentes entregan $\sum \mathbf{V}_k\mathbf{I}_k^* = 577.286 + j104.581\,\text{VA}$, lo mismo que $\sum |\mathbf{I}_k|^2\mathbf{Z}_k$ en la carga.
La netlist de la caja simula la estrella sin neutro.
