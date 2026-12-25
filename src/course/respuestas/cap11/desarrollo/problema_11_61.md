*Planteo.*
En la figura 11.80, la fuente $100\angle 90^\circ\,\text{V}$ ($+$ arriba) entrega la corriente $\mathbf{I}_o$ a una carga de 2 kVA con fp 0.707 adelantado, conectada entre sus bornes, y a la serie de dos cargas en paralelo con ella: una de 1.2 kW y 0.8 kVAR capacitivos y otra de 4 kW con fp 0.9 atrasado.
Se piden $\mathbf{I}_o$ y la potencia compleja total que entrega la fuente.
El enunciado no dice si la tensión es de pico o eficaz: se toma eficaz, como hace el libro desde la sección 11.4; con la tensión de pico, las mismas potencias piden el doble de corriente.

*Ecuaciones.*
La potencia compleja se conserva sea cual sea la conexión:

$$
\mathbf{S} = \sum_k \mathbf{S}_k,
\qquad
\mathbf{I}_o = \left(\frac{\mathbf{S}}{\mathbf{V}}\right)^*
$$

*Solución.*
Las tres cargas: $1200 - j800\,\text{VA}$; $2000(0.707 - j0.707214) = 1414 - j1414.43\,\text{VA}$; y $4000 + j4000 \cdot 0.484322 = 4000 + j1937.29\,\text{VA}$.

$$
\mathbf{S} = 6614 - j277.139 = 6619.8\angle -2.39939^\circ\,\text{VA}
$$

$$
\mathbf{I}_o = \left(\frac{6619.8\angle -2.39939^\circ}{100\angle 90^\circ}\right)^* = 66.198\angle 92.3994^\circ = -2.77139 + j66.14\,\text{A}\ \text{rms}
$$

Con la tensión de pico: $\mathbf{I}_o = 132.396\angle 92.3994^\circ\,\text{A}$ de pico; la potencia total es la misma en las dos lecturas.

*Verificación.*
Por ramas: la carga de 2 kVA toma $[(1414 - j1414.43)/\mathbf{V}]^* = 20\angle 135.009^\circ\,\text{A}$ y la serie, $[(5200 + j1137.29)/\mathbf{V}]^* = 53.2292\angle 77.6631^\circ\,\text{A}$; la suma es $-2.77139 + j66.14\,\text{A}$, la misma $\mathbf{I}_o$.
La corriente adelanta $2.4^\circ$ a la tensión, como corresponde a una $Q$ total negativa.
El apéndice G imprime $\mathbf{I}_o = 132.4\angle 92.4^\circ\,\text{A}$, la lectura con la tensión de pico.
