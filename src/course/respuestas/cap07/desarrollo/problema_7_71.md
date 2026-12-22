*Planteo.*
En la figura 7.136, la fuente $v_s$ ($+$ arriba) está en la entrada no inversora del amplificador operacional; la entrada inversora va a tierra por un resistor de 10 kΩ y a la salida por otro de 10 kΩ.
La salida alimenta, por el resistor de 20 kΩ, el capacitor de 10 µF, con $v$ ($+$ arriba).
Se pide $v(t)$ para $t > 0$ con $v_s = 3\,\text{V}$ y el dato $v_0 = 0$, que se lee como la tensión inicial del capacitor.

*Ecuaciones.*
Es un amplificador no inversor de ganancia $1 + 10/10 = 2$; con el amplificador ideal la salida es una fuente de tensión ideal de

$$
v_{sal} = 2 \cdot 3 = 6\,\text{V}
$$

que no depende de la corriente que entrega.
El capacitor se carga desde esa fuente a través del de 20 kΩ:

$$
v(0) = 0,
\qquad
v(\infty) = 6\,\text{V},
\qquad
\tau = 20 \times 10^3 \cdot 10 \times 10^{-6}
$$

*Solución.*

$$
\tau = 0.2\,\text{s},
\qquad
v(t) = 6 - 6e^{-5t}\,\text{V}, \quad t > 0
$$

*Verificación.*
LTK en la malla de salida: $20 \times 10^3 \cdot C\,dv/dt + v = 0.2 \cdot 30e^{-5t} + 6 - 6e^{-5t} = 6\,\text{V}$, la tensión de la salida.
