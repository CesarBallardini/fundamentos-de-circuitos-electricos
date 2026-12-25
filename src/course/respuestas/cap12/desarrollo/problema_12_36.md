*Planteo.*
En el esquema, una línea trifásica de $4 + j1\,\Omega$ por fase alimenta una carga de 1 MVA con factor de potencia 0.75 en atraso; la tensión de línea en la carga es 4200 V eficaces (la nota de la respuesta lo aclara).
Se piden a) la potencia compleja de la carga y la que entrega la fuente, b) la pérdida de potencia en la línea y c) la tensión de línea en el extremo de alimentación.
La carga se representa por su estrella equivalente y se toma su tensión de fase $\mathbf{V}_{AN}$ como referencia.

*Ecuaciones.*
Equivalente por fase, con $V_p = 4200/\sqrt{3} = 2424.87\,\text{V}$:

$$
\mathbf{S}_\text{carga} = |\mathbf{S}|\angle \arccos(0.75), \qquad \mathbf{I}_a = \left(\frac{\mathbf{S}_\text{carga}}{3\,\mathbf{V}_{AN}}\right)^*, \qquad \mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(4 + j1)
$$

La pérdida es $3I_L^2 \cdot 4\,\Omega$ y la fuente entrega $\mathbf{S}_\text{carga} + 3I_L^2(4 + j1)$.

*Solución.*
a) $\mathbf{S}_\text{carga} = 1\angle 41.4096^\circ\,\text{MVA} = 750 + j661.438\,\text{kVA}$, y $\mathbf{I}_a = 137.464\angle -41.4096^\circ\,\text{A}$, es decir, $I_L = 10^6/(\sqrt{3} \cdot 4200) = 137.464\,\text{A}$.

$$
\mathbf{S}_\text{fuente} = 750 + j661.438 + 3 \cdot 137.464^2\,(4 + j1) = 976.757 + j718.127\,\text{kVA}
$$

b) $P_\text{línea} = 3 \cdot 137.464^2 \cdot 4 = 226.757\,\text{kW}$.
c) La caída por fase es $\mathbf{I}_a(4 + j1) = 503.317 - j260.598\,\text{V}$, así que

$$
\mathbf{V}_{an} = 2424.87 + 503.317 - j260.598 = 2939.76\angle -5.08572^\circ\,\text{V}, \qquad V_L = \sqrt{3} \cdot 2939.76 = 5091.82\,\text{V}
$$

*Verificación.*
La potencia que entrega la fuente calculada con su tensión, $3\mathbf{V}_{an}\mathbf{I}_a^* = 3 \cdot 2939.76\angle -5.08572^\circ \cdot 137.464\angle 41.4096^\circ = 976.757 + j718.127\,\text{kVA}$, coincide con la suma de a).
La línea pierde casi un cuarto de la potencia activa que entrega la fuente (226.8 de 976.8 kW), porque su resistencia es grande frente a la de la carga por fase, $V_p^2\cdot 0.75/(|\mathbf{S}|/3) = 13.23\,\Omega$.
