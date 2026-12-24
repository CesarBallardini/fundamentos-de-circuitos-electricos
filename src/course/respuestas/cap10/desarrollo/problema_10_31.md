*Planteo.*
En la figura 10.79, la fuente de $100\angle 120^\circ\,\text{V}$ ($+$ arriba) llega por el resistor de 80 Ω al nodo $a$, del que baja la reactancia de $-j40\,\Omega$; de $a$ sale la reactancia de $j60\,\Omega$, con $\mathbf{I}_o$ hacia la derecha, hasta el nodo $b$, del que baja otra reactancia de $-j40\,\Omega$ y sale el resistor de 20 Ω hasta la fuente de $60\angle -30^\circ\,\text{V}$ ($+$ arriba).
Se pide $\mathbf{I}_o$ con el análisis de lazos.

*Ecuaciones.*
Tres lazos en sentido horario: el 1 con la fuente izquierda, los 80 Ω y la primera $-j40\,\Omega$; el 2 con las dos reactancias de $-j40\,\Omega$ y la de $j60\,\Omega$; el 3 con la segunda $-j40\,\Omega$, los 20 Ω y la fuente derecha, en la que entra por el $+$.
La corriente del lazo central es $\mathbf{I}_o$:

$$
\begin{bmatrix} 80 - j40 & j40 & 0 \\ j40 & -j20 & j40 \\ 0 & j40 & 20 - j40 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1 \\ \mathbf{I}_2 \\ \mathbf{I}_3 \end{bmatrix}
=
\begin{bmatrix} 100\angle 120^\circ \\ 0 \\ -60\angle -30^\circ \end{bmatrix}
$$

con $-j20 = -j40 + j60 - j40$, $100\angle 120^\circ = -50 + j86.6025\,\text{V}$ y $60\angle -30^\circ = 51.9615 - j30\,\text{V}$.

*Solución.*
El determinante vale $80\,000 - j128\,000$, y

$$
\mathbf{I}_1 = 0.0411805 + j0.581914\,\text{A},
\qquad
\mathbf{I}_3 = 0.480027 + j0.375223\,\text{A}
$$

$$
\mathbf{I}_o = \mathbf{I}_2 = 1.04242 + j1.91428 = 2.1797\angle 61.4296^\circ\,\text{A}
$$

*Verificación.*
Análisis nodal en $a$ y $b$, con las fuentes transformadas en $100\angle 120^\circ/80 = -0.625 + j1.08253\,\text{A}$ y $60\angle -30^\circ/20 = 2.59808 - j1.5\,\text{A}$:

$$
\begin{bmatrix} 0.0125 + j0.00833333 & j0.0166667 \\ j0.0166667 & 0.05 + j0.00833333 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_a \\ \mathbf{V}_b \end{bmatrix}
=
\begin{bmatrix} -0.625 + j1.08253 \\ 2.59808 - j1.5 \end{bmatrix}
$$

da $\mathbf{V}_a = -53.2944 + j40.0494\,\text{V}$ y $\mathbf{V}_b = 61.5621 - j22.4955\,\text{V}$, y $(\mathbf{V}_a - \mathbf{V}_b)/(j60) = 1.04242 + j1.91428\,\text{A}$.
La netlist de la caja simula el circuito y da el mismo fasor.
