*Planteo.*
En el esquema, una línea de $1 + j3\,\Omega$ por fase alimenta una delta balanceada $\mathbf{Z}_\Delta$ que absorbe en total $\mathbf{S} = 12 + j5\,\text{kVA}$ con 240 V eficaces de línea en sus bornes $A$, $B$, $C$.
Se piden el módulo de la tensión de línea en el extremo de la fuente y el factor de potencia de la fuente.

*Ecuaciones.*
La delta se reemplaza por su estrella equivalente, y la tensión de fase en la carga se toma como referencia, $\mathbf{V}_{AN} = 240/\sqrt{3}\angle 0^\circ = 138.564\angle 0^\circ\,\text{V}$.
Cada fase toma un tercio de la potencia; la corriente de línea sale de $\mathbf{S}/3 = \mathbf{V}_{AN}\mathbf{I}_a^*$ y la tensión de la fuente, de la LTK en la fase a:

$$
\mathbf{I}_a = \left(\frac{\mathbf{S}/3}{\mathbf{V}_{AN}}\right)^*, \qquad \mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(1 + j3), \qquad V_L = \sqrt{3}\,|\mathbf{V}_{an}|
$$

El factor de potencia de la fuente es el coseno del ángulo entre $\mathbf{V}_{an}$ e $\mathbf{I}_a$.

*Solución.*
Con $\mathbf{S}/3 = 4000 + j1666.67\,\text{VA}$:

$$
\mathbf{I}_a = \frac{4000 - j1666.67}{138.564} = 28.8675 - j12.0281 = 31.2731\angle -22.6199^\circ\,\text{A}
$$

La caída en la línea es $\mathbf{I}_a(1 + j3) = 64.9519 + j74.5744\,\text{V}$, así que

$$
\mathbf{V}_{an} = 203.516 + j74.5744 = 216.749\angle 20.1244^\circ\,\text{V}, \qquad V_L = \sqrt{3} \cdot 216.749 = 375.42\,\text{V}
$$

$$
\text{fp} = \cos(20.1244^\circ + 22.6199^\circ) = \cos 42.7442^\circ = 0.73439, \text{ en atraso}
$$

*Verificación.*
Balance de potencia: la fuente entrega $3\mathbf{V}_{an}\mathbf{I}_a^* = 14934 + j13802.1\,\text{VA}$; la línea absorbe $3 \cdot 31.2731^2(1 + j3) = 2934.03 + j8802.08\,\text{VA}$, que con los $12000 + j5000\,\text{VA}$ de la carga da la misma suma.
El factor de potencia, calculado como $P/|\mathbf{S}|$ de la fuente, es $14934/|14934 + j13802.1| = 0.73439$.
