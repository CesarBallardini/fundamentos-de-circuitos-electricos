*Planteo.*
En el esquema, una fuente en estrella balanceada de secuencia abc con $V_p = 210\,\text{V}$ eficaces alimenta una estrella desbalanceada, $\mathbf{Z}_A = 80\,\Omega$, $\mathbf{Z}_B = 60 + j90\,\Omega$ y $\mathbf{Z}_C = j80\,\Omega$, con los neutros unidos por un conductor sin impedancia.
Se piden las corrientes de línea y la potencia compleja total que recibe la carga.

*Ecuaciones.*
Con $\mathbf{V}_{an} = 210\angle 0^\circ\,\text{V}$ como referencia, el neutro pone cada impedancia bajo la tensión de su fase, así que las fases se resuelven por separado:

$$
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{\mathbf{Z}_A}, \quad \mathbf{I}_b = \frac{\mathbf{V}_{bn}}{\mathbf{Z}_B}, \quad \mathbf{I}_c = \frac{\mathbf{V}_{cn}}{\mathbf{Z}_C}, \qquad \mathbf{S} = \sum \mathbf{V}_{xn}\mathbf{I}_x^*
$$

*Solución.*
Con $\mathbf{Z}_B = 108.167\angle 56.3099^\circ\,\Omega$ y $\mathbf{Z}_C = 80\angle 90^\circ\,\Omega$:

$$
\mathbf{I}_a = 2.625\angle 0^\circ\,\text{A}, \qquad \mathbf{I}_b = \frac{210\angle -120^\circ}{108.167\angle 56.3099^\circ} = 1.94145\angle -176.31^\circ\,\text{A}, \qquad \mathbf{I}_c = \frac{210\angle 120^\circ}{80\angle 90^\circ} = 2.625\angle 30^\circ\,\text{A}
$$

$$
\mathbf{S} = 210 \cdot 2.625 + 210\angle -120^\circ \cdot 1.94145\angle 176.31^\circ + 210\angle 120^\circ \cdot 2.625\angle -30^\circ = 777.404 + j890.481\,\text{VA}
$$

*Verificación.*
Fase por fase, $V_p^2/\mathbf{Z}^*$: $551.25\,\text{W}$ en el resistor, $226.154 + j339.231\,\text{VA}$ en la fase b y $j551.25\,\text{VA}$ en la bobina; la suma es la $\mathbf{S}$ hallada.
Con el neutro, las corrientes no suman cero: por él vuelve $\mathbf{I}_a + \mathbf{I}_b + \mathbf{I}_c = 3.19016\angle 21.8547^\circ\,\text{A}$.
La netlist de la caja simula el sistema con el neutro.
