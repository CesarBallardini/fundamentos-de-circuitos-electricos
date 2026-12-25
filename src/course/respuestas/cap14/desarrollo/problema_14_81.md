*Planteo.*
En la figura 14.98, entre los bornes están en paralelo el capacitor $C$, la rama de $R$ en serie con $L$ y la conductancia $G$; su impedancia es $\mathbf{Z}(s) = 1000(s + 1)/[(s + 1 + j50)(s + 1 - j50)]$.
Se piden a) $R$, $L$, $C$ y $G$, y b) los valores que multiplican la frecuencia de resonancia por $10^3$ con un escalamiento en frecuencia.

*Ecuaciones.*
La admitancia es la suma de las tres ramas:

$$
\mathbf{Y}(s) = sC + G + \frac{1}{R + sL}
\quad\Rightarrow\quad
\mathbf{Z}(s) = \frac{R + sL}{(sC + G)(R + sL) + 1} = \frac{1}{C}\,\frac{s + R/L}{s^2 + s\left(\dfrac{R}{L} + \dfrac{G}{C}\right) + \dfrac{1 + GR}{LC}}
$$

y la dada, con el denominador desarrollado, es $\mathbf{Z}(s) = 1000(s + 1)/(s^2 + 2s + 2501)$.

*Solución.*
a) Igualando término a término:

$$
\frac{1}{C} = 1000,
\qquad
\frac{R}{L} = 1,
\qquad
\frac{R}{L} + \frac{G}{C} = 2,
\qquad
\frac{1 + GR}{LC} = 2501
$$

La primera da $C = 1\,\text{mF}$; la tercera, $G/C = 1$ y $G = 1\,\text{mS}$; con $R = L$, la cuarta queda $1/(0.001L) + 1 = 2501$, así que $0.001L = 1/2500$ y

$$
L = 0.4\,\text{H},
\qquad
R = 0.4\,\Omega,
\qquad
C = 1\,\text{mF},
\qquad
G = 1\,\text{mS}
$$

b) Con $K_f = 1000$ y $K_m = 1$, $R$ y $G$ no cambian, y

$$
L' = \frac{0.4}{1000} = 0.4\,\text{mH},
\qquad
C' = \frac{10^{-3}}{1000} = 1\,\mu\text{F}
$$

*Verificación.*
Con los valores de a), la impedancia de las tres ramas en paralelo en $s = j3$ da $0.404180 + j1.20288\,\Omega$, el mismo valor que la fórmula dada.
Con los de b), la red en $s = j3000$ da también $0.404180 + j1.20288\,\Omega$: la respuesta se corrió a $\omega' = 1000\,\omega$, y los polos pasan de $-1 \pm j50$ a $-1000 \pm j50000$.
