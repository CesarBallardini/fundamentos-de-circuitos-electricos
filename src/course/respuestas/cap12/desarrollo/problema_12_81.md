*Planteo.*
En el esquema, una fuente balanceada alimenta, por una línea de $0.02 + j0.05\,\Omega$ por fase, cuatro cargas balanceadas en paralelo con 480 V de línea en sus bornes: 150 kVA con fp 0.8 en adelanto, 100 kW con fp 1, 200 kVA con fp 0.6 en atraso, y 80 kW con 95 kvar inductivos.
Se pide el módulo de la tensión de línea en la fuente.

*Ecuaciones.*
Las potencias de las cargas se suman; con la tensión de fase en las cargas como referencia, $\mathbf{V}_{AN} = 480/\sqrt{3}\angle 0^\circ = 277.128\angle 0^\circ\,\text{V}$, el equivalente por fase da la corriente y la tensión de la fuente:

$$
\mathbf{S} = \sum \mathbf{S}_k, \qquad \mathbf{I}_a = \left(\frac{\mathbf{S}/3}{\mathbf{V}_{AN}}\right)^*, \qquad \mathbf{V}_{an} = \mathbf{V}_{AN} + \mathbf{I}_a(0.02 + j0.05), \qquad V_L = \sqrt{3}\,|\mathbf{V}_{an}|
$$

*Solución.*
Las cuatro cargas son $120 - j90$, $100$, $120 + j160$ y $80 + j95\,\text{kVA}$:

$$
\mathbf{S} = 420000 + j165000 = 451248\angle 21.4477^\circ\,\text{VA}
$$

$$
\mathbf{I}_a = \frac{140000 - j55000}{277.128} = 505.181 - j198.464 = 542.767\angle -21.4477^\circ\,\text{A}
$$

La caída en la línea es $\mathbf{I}_a(0.02 + j0.05) = 20.0268 + j21.2898\,\text{V}$:

$$
\mathbf{V}_{an} = 297.155 + j21.2898 = 297.917\angle 4.09798^\circ\,\text{V}, \qquad V_L = \sqrt{3} \cdot 297.917 = 516.007\,\text{V}
$$

*Verificación.*
Balance de potencia: la línea absorbe $3 \cdot 542.767^2(0.02 + j0.05) = 17675.8 + j44189.5\,\text{VA}$, y con las cargas suma $437676 + j209189\,\text{VA}$, que es $3\mathbf{V}_{an}\mathbf{I}_a^*$.
Su módulo dividido por $\sqrt{3}\,I_L$ da otra vez 516.007 V.
