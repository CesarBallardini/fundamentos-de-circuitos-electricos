*Planteo.*
En la figura 11.47, la fuente $10\cos 4t\,\text{V}$ ($+$ arriba) llega por el resistor de 2 Ω al nodo $b$, del que baja el capacitor de 1/20 F con $v_o$ ($+$ arriba).
De $b$ al nodo $c$ van el resistor de 4 Ω y, por arriba, la fuente de corriente controlada $0.5v_o$, con la flecha de $b$ hacia $c$; de $c$ bajan el inductor de 1 H y la carga $\mathbf{Z}_L$.
Se pide la máxima potencia que recibe $\mathbf{Z}_L$; el fasor de la fuente es de pico, $10\angle 0^\circ\,\text{V}$.

*Ecuaciones.*
A $\omega = 4\,\text{rad/s}$: $1/(j\omega C) = 1/(j0.2) = -j5\,\Omega$ y $j\omega L = j4\,\Omega$.
Sin la carga, con $\mathbf{V}_o = \mathbf{V}_b$, las LCK en $b$ y en $c$ son

$$
\frac{10 - \mathbf{V}_b}{2} = \frac{\mathbf{V}_b}{-j5} + \frac{\mathbf{V}_b - \mathbf{V}_c}{4} + 0.5\mathbf{V}_b,
\qquad
\frac{\mathbf{V}_b - \mathbf{V}_c}{4} + 0.5\mathbf{V}_b = \frac{\mathbf{V}_c}{j4}
$$

$$
\begin{bmatrix} 1.25 + j0.2 & -0.25 \\ -0.75 & 0.25 - j0.25 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_b \\ \mathbf{V}_c \end{bmatrix}
=
\begin{bmatrix} 5 \\ 0 \end{bmatrix}
$$

Para $\mathbf{Z}_{Th}$, la fuente de 10 V se anula (la controlada queda) y se inyecta 1 A en $c$: la misma matriz con el vector $[0,\ 1]$.

*Solución.*
El primer sistema da $\mathbf{V}_o = 5.49451 + j1.0989\,\text{V}$ y $\mathbf{V}_{Th} = \mathbf{V}_c = 6.59341 + j9.89011 = 11.8864\angle 56.3099^\circ\,\text{V}$; el segundo, $\mathbf{Z}_{Th} = 1.67033 + j3.64835\,\Omega$.

$$
\mathbf{Z}_L = \mathbf{Z}_{Th}^* = 1.67033 - j3.64835\,\Omega
$$

$$
P_{máx} = \frac{|\mathbf{V}_{Th}|^2}{8R_{Th}} = \frac{11.8864^2}{8 \cdot 1.67033} = 10.5733\,\text{W}
$$

*Verificación.*
Corriente de cortocircuito: con $c$ unido a la referencia, la LCK en $b$ da $\mathbf{V}_b(1.25 + j0.2) = 5$, o sea $\mathbf{V}_b = 3.90016 - j0.624025\,\text{V}$, y al corto llegan $\mathbf{V}_b/4 + 0.5\mathbf{V}_b = 2.92512 - j0.468019\,\text{A}$.
El cociente $\mathbf{V}_{Th}/\mathbf{I}_{cc} = 1.67033 + j3.64835\,\Omega$ coincide con $\mathbf{Z}_{Th}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito.
