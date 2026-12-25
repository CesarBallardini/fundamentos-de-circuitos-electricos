*Planteo.*
En el esquema, una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 100\angle 20^\circ\,\text{V}$ eficaces alimenta, por líneas de $0.6 + j1.2\,\Omega$ por fase, una carga en estrella de $10 + j14\,\Omega$ por fase.
Se piden las corrientes de línea y las tensiones de la carga $\mathbf{V}_{AN}$, $\mathbf{V}_{BN}$ y $\mathbf{V}_{CN}$.

*Ecuaciones.*
El sistema estrella-estrella es balanceado: $N$ está al potencial de $n$ y la fase a forma un lazo con la fuente, la línea y la carga en serie.

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_l + \mathbf{Z}_Y}, \qquad \mathbf{V}_{AN} = \mathbf{I}_a\mathbf{Z}_Y
$$

con $\mathbf{Z}_l + \mathbf{Z}_Y = 10.6 + j15.2 = 18.5311\angle 55.1093^\circ\,\Omega$ y $\mathbf{Z}_Y = 17.2047\angle 54.4623^\circ\,\Omega$.

*Solución.*

$$
\mathbf{I}_a = \frac{100\angle 20^\circ}{18.5311\angle 55.1093^\circ} = 5.39635\angle -35.1093^\circ\,\text{A}
$$

$\mathbf{I}_b = 5.3963\angle -155.11^\circ\,\text{A}$ e $\mathbf{I}_c = 5.3963\angle 84.89^\circ\,\text{A}$.

$$
\mathbf{V}_{AN} = 5.39635\angle -35.1093^\circ \cdot 17.2047\angle 54.4623^\circ = 92.8423\angle 19.353^\circ\,\text{V}
$$

$\mathbf{V}_{BN} = 92.842\angle -100.65^\circ\,\text{V}$ y $\mathbf{V}_{CN} = 92.842\angle 139.35^\circ\,\text{V}$.

*Verificación.*
LTK en la fase a: la caída en la línea, $\mathbf{I}_a(0.6 + j1.2) = 6.37308 + j3.43523\,\text{V}$, más $\mathbf{V}_{AN} = 87.5962 + j30.7668\,\text{V}$ da $93.9693 + j34.2020 = 100\angle 20^\circ\,\text{V}$.
Balance de potencia: las fuentes entregan $3\mathbf{V}_{an}\mathbf{I}_a^* = 926.034 + j1327.90\,\text{VA}$, la suma de lo que absorben las líneas, $3 \cdot 5.39635^2(0.6 + j1.2) = 52.417 + j104.834\,\text{VA}$, y la carga, $873.617 + j1223.06\,\text{VA}$.
La netlist de la caja simula las tres fases.
