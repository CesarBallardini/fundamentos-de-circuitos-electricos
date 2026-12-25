*Planteo.*
En la figura 12.50, una fuente en delta de 173 V eficaces (de $a$ a $b$, $173\angle 0^\circ$ con el $+$ en $a$; de $b$ a $c$, $173\angle -120^\circ$ con el $+$ en $b$; de $c$ a $a$, $173\angle 120^\circ$ con el $+$ en $c$) se une sin impedancia de línea a una delta con 30 Ω y $j10\,\Omega$ en serie en cada rama ($AB$, $BC$ y la de la derecha, $CA$).
Se piden las corrientes de fase y de línea.

*Ecuaciones.*
Sin impedancia de línea, $A$, $B$ y $C$ coinciden con $a$, $b$ y $c$: cada rama de la carga queda en paralelo con una fuente, y la secuencia es abc.

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{\mathbf{Z}_\Delta}, \qquad \mathbf{Z}_\Delta = 30 + j10 = 31.6228\angle 18.4349^\circ\,\Omega, \qquad \mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA}
$$

*Solución.*

$$
\mathbf{I}_{AB} = \frac{173\angle 0^\circ}{31.6228\angle 18.4349^\circ} = 5.47074\angle -18.4349^\circ = 5.19 - j1.73\,\text{A}
$$

$\mathbf{I}_{BC} = 5.4707\angle -138.43^\circ\,\text{A}$ e $\mathbf{I}_{CA} = 5.4707\angle 101.57^\circ\,\text{A}$.
Las corrientes de línea son $\sqrt{3}$ veces mayores y atrasan $30^\circ$:

$$
\mathbf{I}_a = 9.4756\angle -48.4349^\circ\,\text{A}, \qquad \mathbf{I}_b = 9.4756\angle -168.43^\circ\,\text{A}, \qquad \mathbf{I}_c = 9.4756\angle 71.57^\circ\,\text{A}
$$

*Verificación.*
LCK en A en forma rectangular: $\mathbf{I}_{CA} = -1.09678 + j5.35967\,\text{A}$, así que $\mathbf{I}_{AB} - \mathbf{I}_{CA} = 6.28678 - j7.08967 = 9.4756\angle -48.4349^\circ\,\text{A}$.
Potencia: las ramas disipan $3 \cdot 5.47074^2 \cdot 30 = 2693.61\,\text{W}$, igual a $\sqrt{3}\,V_LI_L\cos 18.4349^\circ = \sqrt{3} \cdot 173 \cdot 9.4756 \cdot 0.948683$.
La netlist de la caja simula las dos deltas.
