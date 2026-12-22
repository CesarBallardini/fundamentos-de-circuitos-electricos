*Planteo.*
En la figura 6.91b), el diferenciador tiene el capacitor de 0.01 µF desde la fuente $v_i$ hasta la entrada inversora y el resistor de 20 kΩ de la salida a esa entrada; la entrada no inversora va a tierra.
La entrada es el triángulo de la figura 6.91a): sube de 0 a 10 en 1 s, baja a $-10$ en 3 s y vuelve a 0 en 4 s; se toma $v_i$ en volts.
Se pide la forma de onda de $v_o$.

*Ecuaciones.*
La corriente del capacitor, $C\,dv_i/dt$, llega a la tierra virtual y sigue por el resistor:

$$
v_o = -RC\,\frac{dv_i}{dt},
\qquad
RC = 20 \times 10^{3} \cdot 0.01 \times 10^{-6} = 0.2\,\text{ms}
$$

*Solución.*
Las pendientes de la entrada son $+10\,\text{V/s}$ en $0 < t < 1$, $-10\,\text{V/s}$ en $1 < t < 3$ y $+10\,\text{V/s}$ en $3 < t < 4\,\text{s}$:

$$
v_o = -0.2 \times 10^{-3} \cdot (\pm 10) = \mp 2\,\text{mV}
$$

La salida es una onda cuadrada: $-2\,\text{mV}$ en $0 < t < 1\,\text{s}$, 2 mV en $1 < t < 3\,\text{s}$ y $-2\,\text{mV}$ en $3 < t < 4\,\text{s}$.

*Verificación.*
Al revés, $v_i = -\frac{1}{RC}\int_0^t v_o\,d\tau$: en $t = 1\,\text{s}$ da $-\frac{1}{0.2 \times 10^{-3}} \cdot (-2 \times 10^{-3}) \cdot 1 = 10\,\text{V}$, el pico de la figura, y en $t = 3\,\text{s}$, $10 - 20 = -10\,\text{V}$.
La corriente del capacitor, $0.01\,\mu\text{F} \cdot 10\,\text{V/s} = 0.1\,\mu\text{A}$, por 20 kΩ da los 2 mV.
