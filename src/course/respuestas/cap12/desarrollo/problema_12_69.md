*Planteo.*
En el esquema, una línea de $0.4 - j0.8\,\Omega$ por fase alimenta tres cargas balanceadas en paralelo con 208 V eficaces de línea y 60 Hz en sus bornes: la carga 1 toma 16 kVA con fp 0.85 en atraso, la 2, 12 kVA con fp 0.6 en atraso y la 3, 8 kW con fp 1.
Se piden la corriente de línea y la potencia compleja suministrada.

*Ecuaciones.*
Las potencias complejas de las cargas se suman; la corriente de línea sale del total a 208 V, y la fuente entrega además lo que absorbe la línea:

$$
\mathbf{S}_c = \mathbf{S}_1 + \mathbf{S}_2 + \mathbf{S}_3, \qquad I_L = \frac{|\mathbf{S}_c|}{\sqrt{3} \cdot 208}, \qquad \mathbf{S}_f = \mathbf{S}_c + 3I_L^2(0.4 - j0.8)
$$

*Solución.*
$\mathbf{S}_1 = 16000\angle 31.7883^\circ = 13600 + j8428.52\,\text{VA}$, $\mathbf{S}_2 = 12000\angle 53.1301^\circ = 7200 + j9600\,\text{VA}$ y $\mathbf{S}_3 = 8000\,\text{VA}$:

$$
\mathbf{S}_c = 28800 + j18028.5 = 33977.5\angle 32.0462^\circ\,\text{VA}, \qquad I_L = \frac{33977.5}{\sqrt{3} \cdot 208} = 94.312\,\text{A}
$$

La línea absorbe $3 \cdot 94.312^2(0.4 - j0.8) = 10673.7 - j21347.4\,\text{VA}$, así que la fuente entrega

$$
\mathbf{S}_f = 39473.7 - j3318.88 = 39613\angle -4.80603^\circ\,\text{VA}
$$

La potencia compleja que reciben las cargas es $\mathbf{S}_c$; la de la fuente incluye la línea.

*Verificación.*
Equivalente por fase con $\mathbf{V}_{AN} = 120.089\angle 0^\circ\,\text{V}$: $\mathbf{I}_a = (\mathbf{S}_c/3/\mathbf{V}_{AN})^* = 94.312\angle -32.0462^\circ\,\text{A}$ y $\mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(0.4 - j0.8) = 140.007\angle -36.8522^\circ\,\text{V}$.
Con ellos, $3\mathbf{V}_{an}\mathbf{I}_a^* = 39473.7 - j3318.88\,\text{VA}$, la misma $\mathbf{S}_f$.
