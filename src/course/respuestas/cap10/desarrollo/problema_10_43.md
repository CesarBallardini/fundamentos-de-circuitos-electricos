*Planteo.*
En la figura 10.88, la fuente $5\cos(2t + 10^\circ)\,\text{A}$ sube hacia el nodo $A$, del que baja el inductor de 4 H; de $A$ sale la rama del capacitor de $\tfrac{1}{8}\,\text{F}$ y el resistor de 3 Ω hasta el nodo $B$, donde la fuente $10\cos(2t - 60^\circ)\,\text{V}$ ($+$ arriba) fija la tensión.
$i_x$ recorre esa rama de $B$ hacia $A$.
Se pide $i_x$ por superposición.

*Ecuaciones.*
Con $\omega = 2\,\text{rad/s}$: $\mathbf{I}_s = 5\angle 10^\circ\,\text{A}$, $\mathbf{V}_s = 10\angle -60^\circ\,\text{V}$, el inductor vale $j8\,\Omega$ y la rama $3 + 1/(j2/8) = 3 - j4\,\Omega$.
Sólo la fuente de corriente (la de tensión en corto): la corriente se divide entre el inductor y la rama, y por la rama va de $A$ hacia $B$, contra $i_x$:

$$
\mathbf{I}_x' = -\mathbf{I}_s\,\frac{j8}{j8 + 3 - j4} = -5\angle 10^\circ\,\frac{j8}{3 + j4}
$$

Sólo la fuente de tensión (la de corriente abierta): la rama y el inductor quedan en serie:

$$
\mathbf{I}_x'' = \frac{10\angle -60^\circ}{3 - j4 + j8} = \frac{10\angle -60^\circ}{3 + j4}
$$

*Solución.*
$j8/(3 + j4) = 1.6\angle 36.8699^\circ$ y $|3 + j4| = 5$:

$$
\mathbf{I}_x' = 8\angle -133.13^\circ = -5.46926 - j5.83843\,\text{A},
\qquad
\mathbf{I}_x'' = 2\angle -113.13^\circ = -0.785641 - j1.83923\,\text{A}
$$

$$
\mathbf{I}_x = -6.2549 - j7.67766 = 9.90304\angle -129.169^\circ\,\text{A},
\qquad
i_x(t) = 9.903\cos(2t - 129.2^\circ)\,\text{A}
$$

*Verificación.*
Análisis nodal en $A$ con las dos fuentes: $\mathbf{I}_s + (\mathbf{V}_s - \mathbf{V}_A)/(3 - j4) = \mathbf{V}_A/(j8)$ da $\mathbf{V}_A = 54.4753 - j10.6469\,\text{V}$, y $(\mathbf{V}_s - \mathbf{V}_A)/(3 - j4) = -6.2549 - j7.67766\,\text{A}$.
La netlist de la caja simula el circuito a 2 rad/s y da el mismo fasor.
