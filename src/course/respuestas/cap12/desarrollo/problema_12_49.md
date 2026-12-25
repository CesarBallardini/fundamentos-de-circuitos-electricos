*Planteo.*
En los esquemas, cada fase de una carga balanceada es un resistor de $20\,\Omega$ en serie con una reactancia inductiva de $10\,\Omega$, y la fuente tiene 220 V eficaces de línea.
Se pide la potencia promedio que toma la carga a) conectada en delta (primer esquema) y b) en estrella (segundo).

*Ecuaciones.*
Cada rama de $\mathbf{Z} = 20 + j10\,\Omega$, con $|\mathbf{Z}| = 22.3607\,\Omega$ y $|\mathbf{Z}|^2 = 500\,\Omega^2$, recibe la tensión de línea en delta y la de fase en estrella; sólo su resistencia absorbe potencia promedio:

$$
P = 3\left(\frac{V}{|\mathbf{Z}|}\right)^2 R, \qquad V = V_L \text{ (delta)}, \qquad V = V_L/\sqrt{3} \text{ (estrella)}
$$

*Solución.*
a) En delta, $I_p = 220/22.3607 = 9.8387\,\text{A}$ y

$$
P_\Delta = 3 \cdot 9.8387^2 \cdot 20 = 3 \cdot \frac{220^2}{500} \cdot 20 = 5808\,\text{W}
$$

b) En estrella, $V_p = 220/\sqrt{3} = 127.017\,\text{V}$, $I_p = 127.017/22.3607 = 5.68038\,\text{A}$ y

$$
P_Y = 3 \cdot 5.68038^2 \cdot 20 = 1936\,\text{W}
$$

La delta absorbe el triple que la estrella.

*Verificación.*
Con $P = \sqrt{3}\,V_LI_L\,\text{fp}$ y $\text{fp} = 20/22.3607 = 0.894427$: en delta $I_L = \sqrt{3} \cdot 9.8387 = 17.0411\,\text{A}$ y $\sqrt{3} \cdot 220 \cdot 17.0411 \cdot 0.894427 = 5808\,\text{W}$; en estrella $I_L = 5.68038\,\text{A}$ y $\sqrt{3} \cdot 220 \cdot 5.68038 \cdot 0.894427 = 1936\,\text{W}$.
Con la potencia compleja, $3V^2/\mathbf{Z}^*$ da $5808 + j2904\,\text{VA}$ y $1936 + j968\,\text{VA}$, con las mismas partes reales.
La netlist de la caja simula las dos conexiones.
