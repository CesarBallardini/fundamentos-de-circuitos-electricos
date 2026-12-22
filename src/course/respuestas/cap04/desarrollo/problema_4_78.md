*Planteo.*
Es el modelo de transistor de la figura 4.118 (problema 4.52): a la izquierda, la fuente de 6 V (con el $+$ arriba) y el resistor de 3 kΩ llegan a un conductor que baja a la línea inferior con $I_o$; a la derecha, la fuente $20I_o$ baja de $a$ a la línea inferior, que es $b$, con el resistor de 2 kΩ en paralelo.
El libro pide PSpice; se usa ngspice, con $V_{Th}$ de circuito abierto y $R_{Th} = v_{ca}/i_{cc}$.

*Ecuaciones.*

$$
I_o = \frac{6}{3\,\text{k}\Omega},
\qquad
v_{ca} = -20I_o \cdot 2\,\text{k}\Omega,
\qquad
i_{cc} = -20I_o
$$

En cortocircuito, el resistor de 2 kΩ queda anulado y la corriente de la fuente vuelve de $b$ a $a$ por el cortocircuito, de ahí el signo.

*Solución.*
$I_o = 2\,\text{mA}$, $v_{ca} = -80\,\text{V}$ e $i_{cc} = -40\,\text{mA}$:

$$
V_{Th} = -80\,\text{V},
\qquad
R_{Th} = \frac{-80}{-0.04} = 2\,\text{k}\Omega
$$

*Verificación con ngspice.*
En la netlist de la caja, una fuente de 0 V en el conductor mide $I_o$ y una fuente F lleva $20I_o$ de $a$ a tierra.
La copia abierta da $v(a) = -80\,\text{V}$ y la que inyecta 1 A en $a$ da $v(a) = 1920\,\text{V}$: el aumento, $2000\,\Omega$, es $R_{Th}$.
