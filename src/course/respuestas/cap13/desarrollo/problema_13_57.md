*Planteo.*
En la figura 13.122, la fuente $60\angle 90^\circ\,\text{V}$ eficaces ($+$ arriba) envía $\mathbf{I}_1$ por el resistor de 2 Ω al primario de un transformador ideal 1:2, con los dos puntos arriba y los $+$ de $\mathbf{V}_1$ y $\mathbf{V}_2$ en ellos.
$\mathbf{I}_2$ sale por el punto del secundario hacia dos ramas en paralelo: el capacitor de $-j6\,\Omega$ en serie con el resistor de 12 Ω, y la bobina de $j3\,\Omega$, sobre la que está $\mathbf{V}_o$ ($+$ arriba).
Se piden a) $\mathbf{I}_1$ e $\mathbf{I}_2$, b) $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_o$ y c) la potencia compleja que entrega la fuente.

*Ecuaciones.*
Con $n = 2$, los puntos y los sentidos de la figura dan $\mathbf{V}_2 = 2\mathbf{V}_1$ e $\mathbf{I}_2 = \mathbf{I}_1/2$.
La carga del secundario es $\mathbf{Z}_L = (12 - j6) \parallel j3$, que se ve desde el primario como $\mathbf{Z}_L/4$:

$$
\mathbf{I}_1 = \frac{60\angle 90^\circ}{2 + \mathbf{Z}_L/4},
\qquad
\mathbf{V}_1 = \frac{\mathbf{Z}_L}{4}\,\mathbf{I}_1,
\qquad
\mathbf{S} = \mathbf{V}_s\mathbf{I}_1^*
$$

*Solución.*
$\mathbf{Z}_L = (12 - j6)(j3)/(12 - j3) = 0.705882 + j3.17647\,\Omega$, y reflejada, $0.176471 + j0.794118\,\Omega$; la impedancia de entrada es $2.17647 + j0.794118 = 2.31682\angle 20.0452^\circ\,\Omega$.

a)

$$
\mathbf{I}_1 = \frac{60\angle 90^\circ}{2.31682\angle 20.0452^\circ} = 25.8976\angle 69.9548^\circ\,\text{A},
\qquad
\mathbf{I}_2 = 12.9488\angle 69.9548^\circ\,\text{A}
$$

b)

$$
\mathbf{V}_1 = 21.0674\angle 147.426^\circ\,\text{V},
\qquad
\mathbf{V}_2 = \mathbf{V}_o = 42.1348\angle 147.426^\circ\,\text{V}
$$

$\mathbf{V}_o$ es la tensión de la bobina, que está en paralelo con el secundario.

c)

$$
\mathbf{S} = 60\angle 90^\circ \cdot 25.8976\angle -69.9548^\circ = 1459.73 + j532.603 = 1553.86\angle 20.0452^\circ\,\text{VA}
$$

*Verificación.*
Del lado del secundario: la rama de 12 Ω lleva $\mathbf{V}_2/(12 - j6) = 3.14054\angle 173.991^\circ\,\text{A}$ y la bobina $\mathbf{V}_2/j3 = 14.0449\angle 57.4259^\circ\,\text{A}$, que suman $4.43836 + j12.1644\,\text{A} = \mathbf{I}_2$.
Balance: los resistores disipan $2 \cdot 25.8976^2 + 12 \cdot 3.14054^2 = 1341.37 + 118.356 = 1459.73\,\text{W}$; la bobina absorbe $3 \cdot 14.0449^2 = 591.781\,\text{var}$ y el capacitor $-6 \cdot 3.14054^2 = -59.1781\,\text{var}$, que suman $532.603\,\text{var}$.
La netlist de la caja simula el circuito y da los mismos fasores.
