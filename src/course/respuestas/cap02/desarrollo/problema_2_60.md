*Planteo.*
Las tres bombillas del problema 2.59 se conectan en paralelo con la batería de 100 V; $I_{30}$, $I_{40}$ e $I_{50}$ son las corrientes que bajan por las bombillas de 30 W, 40 W y 50 W.
Como en la nota, se conservan las resistencias que se deducen en el problema 2.59, donde las tres llevaban 1.2 A en serie.

*Ecuaciones.*
La resistencia de cada bombilla se obtiene de su potencia en el circuito serie, y en paralelo cada una recibe los 100 V de la batería:

$$
R = \frac{p}{1.2^2},
\qquad
I = \frac{100}{R} = \frac{100 \cdot 1.44}{p}
$$

*Solución.*
Las resistencias son $30/1.44 = 20.833\,\Omega$, $40/1.44 = 27.778\,\Omega$ y $50/1.44 = 34.722\,\Omega$:

$$
I_{30} = \frac{144}{30} = 4.8\,\text{A},
\qquad
I_{40} = \frac{144}{40} = 3.6\,\text{A},
\qquad
I_{50} = \frac{144}{50} = 2.88\,\text{A}
$$

En paralelo, la bombilla de menor potencia en serie (menor resistencia) es la que lleva más corriente.
Si 30, 40 y 50 W fueran en cambio los valores nominales a 100 V, cada corriente sería $p/100$: 0.3, 0.4 y 0.5 A.

*Verificación.*
La batería entrega $4.8 + 3.6 + 2.88 = 11.28\,\text{A}$ y $100 \cdot 11.28 = 1128\,\text{W}$.
Las bombillas absorben $100^2/R$: $10000/20.833 + 10000/27.778 + 10000/34.722 = 480 + 360 + 288 = 1128\,\text{W}$.
Por resistencia equivalente: $1/R_\text{eq} = 1.44\,(1/30 + 1/40 + 1/50) = 0.1128\,\text{S}$, e $I = 100 \cdot 0.1128 = 11.28\,\text{A}$.
