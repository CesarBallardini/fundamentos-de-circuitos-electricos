*Planteo.*
En la figura 10.81 hay tres mallas.
La 1 (arriba a la izquierda) tiene la fuente de $4\angle 90^\circ\,\text{A}$ (flecha hacia arriba) en su lado izquierdo, la reactancia de $j4\,\Omega$ arriba, el resistor central de 2 Ω (con $\mathbf{V}_o$, $+$ arriba) a la derecha y un resistor de 2 Ω abajo.
La 2 (arriba a la derecha) tiene el resistor central, la reactancia de $-j3\,\Omega$ arriba, la fuente de $12\angle 0^\circ\,\text{V}$ ($+$ arriba) a la derecha y otro resistor de 2 Ω abajo.
La 3 (abajo) está formada por los dos resistores inferiores y la fuente de $2\angle 0^\circ\,\text{A}$, con la flecha hacia la derecha.
Se pide $\mathbf{V}_o$ con el análisis de mallas.

*Ecuaciones.*
Con las tres corrientes en sentido horario, las fuentes de corriente están en bordes exteriores: la de la izquierda sube en el sentido de la malla 1, y la de abajo va hacia la derecha, contra el sentido de la malla 3 (que recorre su borde inferior hacia la izquierda):

$$
\mathbf{I}_1 = j4\,\text{A},
\qquad
\mathbf{I}_3 = -2\,\text{A}
$$

La malla 2 recorre la fuente de tensión de $+$ a $-$, una caída de 12 V; el resistor central lleva $\mathbf{I}_2 - \mathbf{I}_1$ y el inferior derecho $\mathbf{I}_2 - \mathbf{I}_3$:

$$
-j3\,\mathbf{I}_2 + 12 + 2(\mathbf{I}_2 - \mathbf{I}_3) + 2(\mathbf{I}_2 - \mathbf{I}_1) = 0
$$

*Solución.*
$(4 - j3)\,\mathbf{I}_2 = 2\mathbf{I}_3 + 2\mathbf{I}_1 - 12 = -16 + j8$, así que

$$
\mathbf{I}_2 = \frac{-16 + j8}{4 - j3} = -3.52 - j0.64\,\text{A}
$$

El resistor central lleva $\mathbf{I}_1 - \mathbf{I}_2$ hacia abajo:

$$
\mathbf{V}_o = 2(\mathbf{I}_1 - \mathbf{I}_2) = 2(3.52 + j4.64) = 7.04 + j9.28 = 11.6482\angle 52.8153^\circ\,\text{V}
$$

*Verificación.*
Análisis nodal modificado, con el nodo central inferior como referencia: el nodo central superior queda en $7.04 + j9.28\,\text{V}$, que es $\mathbf{V}_o$; los demás, $-4 - j8$ (esquina inferior izquierda), $-8.96 + j9.28$ (superior izquierda), $8.96 - j1.28$ ($+$ de la fuente de tensión) y $-3.04 - j1.28\,\text{V}$ (esquina inferior derecha).
Balance de potencia compleja: la fuente de $4\angle 90^\circ\,\text{A}$ entrega $\tfrac{1}{2}(-4.96 + j17.28)(j4)^*$, la de 2 A $\tfrac{1}{2}(0.96 + j6.72) \cdot 2$ y la de tensión, recorrida de $+$ a $-$ por $\mathbf{I}_2$, $-\tfrac{1}{2} \cdot 12\,\mathbf{I}_2^*$; en total, $56.64 + j12.8\,\text{VA}$.
Los tres resistores, con $\mathbf{I}_1 - \mathbf{I}_2 = 3.52 + j4.64$, $\mathbf{I}_1 - \mathbf{I}_3 = 2 + j4$ e $\mathbf{I}_2 - \mathbf{I}_3 = -1.52 - j0.64\,\text{A}$, disipan $56.64\,\text{W}$; el inductor absorbe $\tfrac{1}{2} \cdot 4 \cdot 16 = 32\,\text{var}$ y el capacitor $-\tfrac{1}{2} \cdot 3 \cdot 12.8 = -19.2\,\text{var}$.
La netlist de la caja simula el circuito y da el mismo fasor.
