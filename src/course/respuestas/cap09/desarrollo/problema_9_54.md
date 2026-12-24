*Planteo.*
En la figura 9.61, la fuente $\mathbf{V}_s$ está entre dos nodos de arriba: $b$, en su terminal $+$ (izquierda), y $c$, en su terminal $-$ (derecha).
A la izquierda de $b$ bajan la reactancia de $j4\,\Omega$ y la rama de la reactancia de $-j2\,\Omega$ en serie con el resistor de 2 Ω; a la derecha de $c$ bajan la reactancia de $j2\,\Omega$ y la rama de la reactancia de $-j1\,\Omega$ en serie con el resistor de 1 Ω, por el que baja $\mathbf{I}_o$.
Se sabe que $\mathbf{I}_o = 2\angle 0^\circ\,\text{A}$ y se pide $\mathbf{V}_s$.

*Ecuaciones.*
Se recorre el circuito desde la carga hacia la fuente.
La rama de $\mathbf{I}_o$ fija la tensión de $c$, y la LCK en $c$ da la corriente $\mathbf{I}_f$ que llega a $c$ desde la fuente:

$$
\mathbf{V}_c = \mathbf{I}_o(1 - j1),
\qquad
\mathbf{I}_f = \frac{\mathbf{V}_c}{j2} + \mathbf{I}_o
$$

Esa corriente recorre la fuente y vuelve a $b$ por el lado izquierdo, cuya impedancia es $\mathbf{Z}_i = (2 - j2) \parallel j4$; por eso $\mathbf{V}_b = -\mathbf{I}_f\,\mathbf{Z}_i$, y la LTK sobre la fuente da $\mathbf{V}_s = \mathbf{V}_b - \mathbf{V}_c$.

*Solución.*

$$
\mathbf{V}_c = 2 - j2\,\text{V},
\qquad
\mathbf{I}_f = \frac{2 - j2}{j2} + 2 = -1 - j1 + 2 = 1 - j1\,\text{A}
$$

$$
\mathbf{Z}_i = \frac{(2 - j2)(j4)}{2 + j2} = \frac{8 + j8}{2 + j2} = 4\,\Omega,
\qquad
\mathbf{V}_b = -(1 - j1) \cdot 4 = -4 + j4\,\text{V}
$$

$$
\mathbf{V}_s = -4 + j4 - (2 - j2) = -6 + j6 = 8.48528\angle 135^\circ\,\text{V}
$$

*Verificación.*
El circuito es un solo lazo que pasa por la fuente: a la derecha, $\mathbf{Z}_d = j2 \parallel (1 - j1) = \dfrac{2 + j2}{1 + j1} = 2\,\Omega$; a la izquierda, $\mathbf{Z}_i = 4\,\Omega$.
La LTK del lazo da $\mathbf{V}_s = \mathbf{V}_b - \mathbf{V}_c = -\mathbf{I}_f(\mathbf{Z}_i + \mathbf{Z}_d) = -6\,\mathbf{I}_f$, así que $\mathbf{I}_f = -\mathbf{V}_s/6 = 1 - j1\,\text{A}$, como arriba.
Entonces $\mathbf{V}_c = 2(1 - j1) = 2 - j2\,\text{V}$ e $\mathbf{I}_o = \mathbf{V}_c/(1 - j1) = 2\,\text{A}$, el dato.
La netlist de la caja usa la linealidad: con $\mathbf{V}_s$ de 1 V mide $\mathbf{I}_o$ por volt y divide el dato por esa medida; da el mismo fasor $\mathbf{V}_s$.
