*Planteo.*
En el esquema, el diferenciador tiene $C = 10\,\mu\text{F}$ desde la entrada hasta la entrada inversora $n$ y $R = 250\,\text{k}\Omega$ de la salida a $n$.
La entrada es la rampa $v_i = 12t\,\text{mV}$.
Se pide $v_o$.

*Ecuaciones.*

$$
v_o = -RC\,\frac{dv_i}{dt},
\qquad
RC = 250 \times 10^{3} \cdot 10 \times 10^{-6} = 2.5\,\text{s}
$$

*Solución.*
Con $dv_i/dt = 12\,\text{mV/s}$:

$$
v_o = -2.5 \cdot 12 = -30\,\text{mV}
$$

constante mientras dure la rampa.

*Verificación.*
LCK en $n$: el capacitor lleva $10\,\mu\text{F} \cdot 12\,\text{mV/s} = 0.12\,\mu\text{A}$ hacia $n$, que sigue por el resistor hacia la salida: $v_o = 0 - 250\,\text{k}\Omega \cdot 0.12\,\mu\text{A} = -30\,\text{mV}$.
La netlist de la caja simula el diferenciador con la rampa y mide el mismo valor.
