*Planteo.*
En la figura 11.36, la fuente de $20\angle 30^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 5 Ω, el nodo superior del centro, del que bajan la reactancia de $j4\,\Omega$ y la rama serie del resistor de 8 Ω con la reactancia de $-j6\,\Omega$.
Se piden la potencia promedio de cada resistor y la comprobación de la conservación de la potencia; los fasores son de pico.

*Ecuaciones.*
Las dos ramas en derivación se combinan en

$$
\mathbf{Z}_p = j4 \parallel (8 - j6) = \frac{j4(8 - j6)}{8 - j2} = 1.88235 + j4.47059\,\Omega
$$

La impedancia que ve la fuente es $\mathbf{Z} = 5 + \mathbf{Z}_p = 6.88235 + j4.47059\,\Omega$; la corriente por el resistor de 5 Ω es $\mathbf{I} = \mathbf{V}_s/\mathbf{Z}$, la tensión del nodo central $\mathbf{V} = \mathbf{I}\,\mathbf{Z}_p$ y la corriente de la rama de 8 Ω, $\mathbf{I}_8 = \mathbf{V}/(8 - j6)$.

*Solución.*

$$
\mathbf{I} = \frac{20\angle 30^\circ}{8.20688\angle 33.0067^\circ} = 2.43698\angle -3.00665^\circ\,\text{A}
$$

$$
\mathbf{V} = 11.8211\angle 64.1597^\circ\,\text{V},
\qquad
\mathbf{I}_8 = \frac{\mathbf{V}}{10\angle -36.8699^\circ} = 1.18211\angle 101.03^\circ\,\text{A}
$$

$$
P_{5\,\Omega} = \tfrac{1}{2} \cdot 2.43698^2 \cdot 5 = 14.8472\,\text{W},
\qquad
P_{8\,\Omega} = \tfrac{1}{2} \cdot 1.18211^2 \cdot 8 = 5.58952\,\text{W}
$$

*Verificación.*
Conservación de la potencia: la fuente entrega

$$
\tfrac{1}{2}\mathbf{V}_s\mathbf{I}^* = 20.4367 + j13.2751\,\text{VA}
$$

y su parte real es $14.8472 + 5.58952 = 20.4367\,\text{W}$, la suma de lo que disipan los dos resistores.
La parte reactiva también se conserva: el inductor toma $\tfrac{1}{2}|\mathbf{V}|^2/4 = 17.4672\,\text{VAR}$ y el capacitor $-\tfrac{1}{2} \cdot 1.18211^2 \cdot 6 = -4.19214\,\text{VAR}$, que suman $13.2751\,\text{VAR}$.
La netlist de la caja simula el circuito y da las mismas potencias.
