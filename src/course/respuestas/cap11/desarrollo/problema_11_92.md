*Planteo.*
En la figura 11.97, una línea de 550 V alimenta tres cargas en paralelo: un motor de 60 kW con fp 0.75 inductivo, un capacitor de 20 kVAR y un alumbrado de 20 kW (resistivo).
Se piden la potencia reactiva y la aparente totales, el fp total y la corriente de la línea; la alimentación se toma monofásica y los 550 V, eficaces.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{S}_m + \mathbf{S}_c + \mathbf{S}_a,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|},
\qquad
I = \frac{|\mathbf{S}|}{V}
$$

con $Q_m = P_m\tan(\cos^{-1}0.75)$ y $\mathbf{S}_c = -j20\,\text{kVA}$.

*Solución.*
$\tan(\cos^{-1}0.75) = 0.881917$, así que $\mathbf{S}_m = 60000 + j52915\,\text{VA}$ y

$$
\mathbf{S} = (60000 + 20000) + j(52915 - 20000) = 80000 + j32915\,\text{VA}
$$

a) $Q = 32915\,\text{VAR}$ y $|\mathbf{S}| = 86506.6\,\text{VA}$.

b) $\text{fp} = 80000/86506.6 = 0.924784$, atrasado.

c) $I = 86506.6/550 = 157.285\,\text{A}$.

*Verificación.*
Por ramas, con la tensión a $0^\circ$: el motor toma $109.091 - j96.2091\,\text{A}$, el capacitor $j36.3636\,\text{A}$ y el alumbrado $36.3636\,\text{A}$.
La suma, $145.455 - j59.8455\,\text{A}$, tiene módulo $157.285\,\text{A}$, la corriente de la línea.
Sin el capacitor, la corriente sería $|80000 + j52915|/550 = 174.394\,\text{A}$: el capacitor la reduce.
