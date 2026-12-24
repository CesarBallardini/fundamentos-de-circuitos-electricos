*Planteo.*
En la figura 9.62, la fuente de $20\angle -90^\circ\,\text{V}$ alimenta el resistor de 12 Ω hasta un nodo $b$ del que baja la reactancia de $-j4\,\Omega$ y sale la impedancia desconocida $\mathbf{Z}$ hacia un nodo $c$; de $c$ baja la reactancia de $j8\,\Omega$, cuya tensión es $\mathbf{V}_o$, con el $+$ arriba.
Se sabe que $\mathbf{V}_o = 4\angle 0^\circ\,\text{V}$ y se pide $\mathbf{Z}$.

*Ecuaciones.*
La corriente de $\mathbf{Z}$ es la de la reactancia de $j8\,\Omega$, y la LCK en $b$ da la tensión de ese nodo:

$$
\mathbf{I}_Z = \frac{\mathbf{V}_o}{j8},
\qquad
\frac{\mathbf{V}_s - \mathbf{V}_b}{12} = \frac{\mathbf{V}_b}{-j4} + \mathbf{I}_Z
\;\Rightarrow\;
\mathbf{V}_b = \frac{\mathbf{V}_s/12 - \mathbf{I}_Z}{\tfrac{1}{12} + \tfrac{1}{-j4}},
\qquad
\mathbf{Z} = \frac{\mathbf{V}_b - \mathbf{V}_o}{\mathbf{I}_Z}
$$

*Solución.*

$$
\mathbf{I}_Z = \frac{4}{j8} = -j0.5\,\text{A},
\qquad
\frac{\mathbf{V}_s}{12} - \mathbf{I}_Z = -j1.66667 + j0.5 = -j1.16667\,\text{A}
$$

$$
\mathbf{V}_b = \frac{-j1.16667}{0.0833333 + j0.25} = -4.2 - j1.4\,\text{V}
$$

$$
\mathbf{Z} = \frac{-4.2 - j1.4 - 4}{-j0.5} = \frac{-8.2 - j1.4}{-j0.5} = 2.8 - j16.4 = 16.6373\angle -80.3112^\circ\,\Omega
$$

La parte real positiva, 2.8 Ω, y la reactancia negativa indican un resistor en serie con un capacitor.

*Verificación.*
En sentido directo, con $\mathbf{Z}$ conocida: la rama de salida vale $\mathbf{Z} + j8 = 2.8 - j8.4\,\Omega$, su paralelo con $-j4\,\Omega$ forma $\mathbf{Z}_b$, y dos divisores de tensión dan

$$
\mathbf{V}_o = \mathbf{V}_s\,\frac{\mathbf{Z}_b}{12 + \mathbf{Z}_b}\,\frac{j8}{2.8 - j8.4} = 4\angle 0^\circ\,\text{V}
$$

el dato.
LCK en $b$ con los números: por el resistor de 12 Ω llegan $(\mathbf{V}_s - \mathbf{V}_b)/12 = 0.35 - j1.55\,\text{A}$, que se reparten en $\mathbf{V}_b/(-j4) = 0.35 - j1.05\,\text{A}$ por el capacitor e $\mathbf{I}_Z = -j0.5\,\text{A}$ por $\mathbf{Z}$.
La netlist de la caja reemplaza $\mathbf{Z}$ por una fuente de corriente igual a $\mathbf{I}_Z$ (teorema de sustitución) y mide la tensión entre $b$ y $c$: da la misma impedancia.
