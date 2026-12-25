*Planteo.*
En el esquema, una fuente en delta con $\mathbf{V}_{ab} = 208\angle 0^\circ\,\text{V}$ eficaces (secuencia abc) alimenta, por líneas de $2 + j1\,\Omega$, una estrella balanceada de $6 + j4\,\Omega$ por fase.
Se pide el módulo de la tensión de línea en la carga, $|\mathbf{V}_{AB}|$.

*Ecuaciones.*
Con la estrella equivalente de la fuente, $\mathbf{V}_{an} = \mathbf{V}_{ab}/(\sqrt{3}\angle 30^\circ)$, el equivalente por fase es un divisor de tensión entre la línea y la carga:

$$
\mathbf{V}_{AN} = \mathbf{V}_{an}\,\frac{\mathbf{Z}_Y}{\mathbf{Z}_l + \mathbf{Z}_Y}, \qquad \mathbf{V}_{AB} = \sqrt{3}\,\mathbf{V}_{AN}\angle 30^\circ
$$

con $\mathbf{Z}_Y = 6 + j4 = 7.2111\angle 33.6901^\circ\,\Omega$ y $\mathbf{Z}_l + \mathbf{Z}_Y = 8 + j5 = 9.43398\angle 32.0054^\circ\,\Omega$.

*Solución.*
$\mathbf{V}_{an} = 120.089\angle -30^\circ\,\text{V}$, $\mathbf{I}_a = \mathbf{V}_{an}/(8 + j5) = 12.7294\angle -62.0054^\circ\,\text{A}$ y

$$
\mathbf{V}_{AN} = 12.7294\angle -62.0054^\circ \cdot 7.2111\angle 33.6901^\circ = 91.793\angle -28.3153^\circ\,\text{V}
$$

$$
\mathbf{V}_{AB} = \sqrt{3} \cdot 91.793\angle 1.68468^\circ = 158.99\angle 1.68468^\circ\,\text{V}, \qquad V_L = 158.99\,\text{V}
$$

*Verificación.*
LTK por fase: la caída en la línea, $\mathbf{I}_a(2 + j1) = 23.19 - j16.5049\,\text{V}$, más $\mathbf{V}_{AN} = 80.81 - j43.5396\,\text{V}$ da $104 - j60.0444 = 120.089\angle -30^\circ\,\text{V}$, la tensión de fase de la fuente.
La respuesta impresa en el apéndice G, 91.79 V, es la tensión de fase de la carga, $|\mathbf{V}_{AN}|$; la de línea que pide el problema es $\sqrt{3}$ veces mayor.
La netlist de la caja simula la fuente en delta y la carga.
