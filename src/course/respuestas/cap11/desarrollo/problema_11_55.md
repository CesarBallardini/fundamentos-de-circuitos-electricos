*Planteo.*
En la figura 11.74, la fuente de $40\angle 0^\circ\,\text{V}$ rms ($+$ arriba) alimenta, por el capacitor de $-j20\,\Omega$, el nodo $b$, del que baja el resistor de 20 Ω; de $b$, el inductor de $j10\,\Omega$ llega a la fuente de $50\angle 90^\circ\,\text{V}$ rms ($+$ arriba), que baja a la referencia.
Se pide la potencia compleja que absorbe cada uno de los cinco elementos, con la convención pasiva: la de una fuente es negativa si entrega.
Los fasores son eficaces: $\mathbf{S} = \mathbf{V}\mathbf{I}^*$.

*Ecuaciones.*
La LCK en $b$, con $\mathbf{V}_a = 40\,\text{V}$ y $\mathbf{V}_c = j50\,\text{V}$:

$$
\frac{\mathbf{V}_b - 40}{-j20} + \frac{\mathbf{V}_b}{20} + \frac{\mathbf{V}_b - j50}{j10} = 0
\quad\Rightarrow\quad
\mathbf{V}_b(0.05 - j0.05) = 5 + j2
$$

*Solución.*

$$
\mathbf{V}_b = \frac{5 + j2}{0.05 - j0.05} = 30 + j70 = 76.1577\angle 66.8014^\circ\,\text{V}
$$

La corriente del capacitor, de $a$ a $b$, es $\mathbf{I}_a = (40 - \mathbf{V}_b)/(-j20) = 3.5 + j0.5\,\text{A}$, y la del inductor, de $b$ a $c$, $\mathbf{I}_c = (\mathbf{V}_b - j50)/(j10) = 2 - j3\,\text{A}$.

Fuente de 40 V (la corriente $\mathbf{I}_a$ sale por su $+$): $\mathbf{S} = -40(3.5 - j0.5) = -140 + j20\,\text{VA}$.
Capacitor: $\mathbf{S} = |\mathbf{I}_a|^2(-j20) = 12.5(-j20) = -j250\,\text{VA}$.
Resistor de 20 Ω: $\mathbf{S} = |\mathbf{V}_b|^2/20 = 5800/20 = 290\,\text{VA}$.
Inductor: $\mathbf{S} = |\mathbf{I}_c|^2(j10) = 13(j10) = j130\,\text{VA}$.
Fuente de 50 V (la corriente $\mathbf{I}_c$ entra por su $+$): $\mathbf{S} = j50(2 + j3) = -150 + j100\,\text{VA}$.

*Verificación.*
La suma de las potencias absorbidas es $(-140 - 150 + 290) + j(20 - 250 + 130 + 100) = 0$: la potencia compleja se conserva.
Las dos fuentes entregan juntas los 290 W que disipa el único resistor; la de 40 V entrega 140 W y la de 50 V, 150 W.
La LCK en $b$ también cierra: $\mathbf{I}_a = \mathbf{V}_b/20 + \mathbf{I}_c = (1.5 + j3.5) + (2 - j3) = 3.5 + j0.5\,\text{A}$.
La netlist de la caja simula el circuito y da las mismas cinco potencias.
