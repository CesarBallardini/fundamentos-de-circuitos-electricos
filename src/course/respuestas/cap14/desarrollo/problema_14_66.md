*Planteo.*
En la figura 14.93, la fuente $v_s$ llega por $R_1$ a la entrada inversora y por $R_3$ a la no inversora, que tiene $R_4$ a tierra; la realimentación es $R_2$ en paralelo con $C$.
Se pide a) demostrar la función de transferencia del enunciado y las condiciones para que el circuito sea b) un pasaaltas y c) un pasabajas.

*Ecuaciones.*
La entrada no inversora toma la tensión del divisor $R_3$-$R_4$, y la inversora queda a la misma tensión:

$$
\mathbf{V}_- = \mathbf{V}_+ = k\,\mathbf{V}_s,
\qquad
k = \frac{R_4}{R_3 + R_4}
$$

LCK en la entrada inversora, que no toma corriente:

$$
\frac{\mathbf{V}_s - \mathbf{V}_+}{R_1} + (\mathbf{V}_o - \mathbf{V}_+)\left(\frac{1}{R_2} + sC\right) = 0
$$

*Solución.*
a) Despejando,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = k - (1 - k)\,\frac{R_2}{R_1(1 + sR_2C)} = \frac{k(1 + sR_2C) - (1 - k)R_2/R_1}{1 + sR_2C}
$$

Al dividir numerador y denominador por $R_2C$ y usar $(1 - k)/k = R_3/R_4$:

$$
\mathbf{H}(s) = \frac{R_4}{R_3 + R_4}\cdot\frac{s + (1/R_1C)(R_1/R_2 - R_3/R_4)}{s + 1/R_2C}
$$

la expresión del enunciado.

b) Un pasaaltas tiene $\mathbf{H}(0) = 0$: el cero tiene que estar en el origen, $R_1/R_2 = R_3/R_4$, es decir $R_1R_4 = R_2R_3$.

c) Un pasabajas tiene $\mathbf{H}(\infty) = 0$, y $\mathbf{H}(\infty) = k$: hace falta $R_4 = 0$ (o $R_3 \to \infty$), que pone a tierra la entrada no inversora; queda $\mathbf{H} = -(R_2/R_1)/(1 + sR_2C)$, un pasabajas inversor.

*Verificación.*
Casos límite de la fórmula: $\mathbf{H}(\infty) = k$, porque $C$ pone en cortocircuito la realimentación y la salida copia $\mathbf{V}_-$; $\mathbf{H}(0) = k(1 - R_2R_3/(R_1R_4))$, la ganancia de cd del circuito resistivo.
Con datos supuestos, $R_1 = R_2 = R_3 = R_4 = 1\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$ (se cumple b)), la LCK evaluada en $s = j1000$ da $\mathbf{V}_o/\mathbf{V}_s = 0.25 + j0.25$, igual a $0.5s/(s + 1000)$; con $R_2 = 2\,\text{k}\Omega$ y $R_4 = 3\,\text{k}\Omega$, la LCK y la fórmula dan las dos $0.65 + j0.2$.
