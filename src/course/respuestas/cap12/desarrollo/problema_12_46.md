*Planteo.*
En los esquemas, tres resistores de $100\,\Omega$ se conectan a una fuente trifásica balanceada de 110 V de línea, sin impedancia de línea: en estrella (primer esquema) o en delta (segundo).
Se pide qué conexión absorbe más potencia promedio.

*Ecuaciones.*
En estrella cada resistor recibe la tensión de fase, $V_p = V_L/\sqrt{3}$; en delta, la tensión de línea entera.
La potencia total es tres veces la de un resistor:

$$
P_Y = 3\,\frac{(V_L/\sqrt{3})^2}{R} = \frac{V_L^2}{R}, \qquad P_\Delta = 3\,\frac{V_L^2}{R}
$$

*Solución.*
$V_p = 110/\sqrt{3} = 63.5085\,\text{V}$, así que

$$
P_Y = 3 \cdot \frac{63.5085^2}{100} = 121\,\text{W}, \qquad P_\Delta = 3 \cdot \frac{110^2}{100} = 363\,\text{W}
$$

La delta absorbe más potencia: el triple de la estrella.

*Verificación.*
Con las corrientes de línea y $P = \sqrt{3}\,V_LI_L$ (fp 1): en estrella $I_L = 63.5085/100 = 0.635085\,\text{A}$ y $\sqrt{3} \cdot 110 \cdot 0.635085 = 121\,\text{W}$; en delta $I_p = 1.1\,\text{A}$, $I_L = \sqrt{3} \cdot 1.1 = 1.90526\,\text{A}$ y $\sqrt{3} \cdot 110 \cdot 1.90526 = 363\,\text{W}$.
El cociente 3 es el mismo que da la estrella equivalente de la delta, $100/3\,\Omega$ por fase.
La netlist de la caja simula las dos conexiones.
