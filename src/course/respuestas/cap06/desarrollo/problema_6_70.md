*Planteo.*
Se pide un circuito de un solo amplificador operacional, un capacitor y resistores de 100 kΩ o menos que dé $v_o = -50\int_0^t v_i\,dt$, con $v_o(0) = 0$.
La respuesta es el integrador inversor del esquema: $R$ de la entrada a la entrada inversora $n$ y $C$ de la salida a $n$, con la entrada no inversora a tierra.
Es un diseño posible; hay otros.

*Ecuaciones.*
La LCK en la tierra virtual $n$, $v_i/R + C\,dv_o/dt = 0$, da

$$
v_o = -\frac{1}{RC}\int_0^t v_i\,dt
$$

de modo que hace falta $1/(RC) = 50\,\text{s}^{-1}$, es decir $RC = 20\,\text{ms}$.

*Solución.*
Con el mayor resistor permitido, $R = 100\,\text{k}\Omega$:

$$
C = \frac{1}{50 \cdot 100 \times 10^{3}} = 0.2 \times 10^{-6}\,\text{F} = 0.2\,\mu\text{F}
$$

El capacitor parte descargado para que $v_o(0) = 0$.
Con un resistor menor el capacitor crece en la misma proporción (por ejemplo, 10 kΩ y 2 µF).

*Verificación.*
Con una entrada de 1 V de cd, la corriente de entrada es $1/100\,\text{k} = 10\,\mu\text{A}$ y carga el capacitor a $10\,\mu\text{A}/0.2\,\mu\text{F} = 50\,\text{V/s}$: $v_o = -50t$, que es $-50\int_0^t 1\,dt$.
La prueba de la solución simula este integrador con esa entrada (netlist `problema-6-70.cir`) y mide $-5\,\text{V}$ en 0.1 s y $-10\,\text{V}$ en 0.2 s.
