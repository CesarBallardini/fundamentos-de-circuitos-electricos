*Planteo.*
En la figura 7.135, la fuente $v_s$ ($+$ arriba) se conecta en $t = 0$, por la llave, a la entrada no inversora del amplificador operacional.
La entrada inversora va a tierra por el resistor de 20 kΩ y a la salida $v_o$ por el capacitor de 5 µF, que parte descargado.
Se pide $v_o$ para $t > 0$ con $v_s = 20\,\text{mV}$.

*Ecuaciones.*
Con el amplificador ideal, la entrada inversora sigue a la no inversora: $v_- = v_s$.
Por el de 20 kΩ baja la corriente constante $v_s/20\,\text{k}\Omega$, y como por la entrada inversora no entra corriente, esa corriente llega desde la salida a través del capacitor:

$$
C\,\frac{d(v_o - v_s)}{dt} = \frac{v_s}{R}
$$

La tensión del capacitor, $v_o - v_s$, parte de cero.

*Solución.*
Con $RC = 20 \times 10^3 \cdot 5 \times 10^{-6} = 0.1\,\text{s}$, la tensión del capacitor crece como una rampa:

$$
v_o - v_s = \frac{v_s}{RC}\,t = \frac{0.02}{0.1}\,t = 0.2t\,\text{V}
$$

$$
v_o(t) = 0.02 + 0.2t\,\text{V}, \quad t > 0
$$

No hay exponencial: la única realimentación es el capacitor, que integra una corriente constante, y $v_o$ crece hasta que el amplificador se satura.

*Verificación.*
Por carga: en $t = 1\,\text{s}$ entró al capacitor $1\,\mu\text{A} \cdot 1\,\text{s} = 1\,\mu\text{C}$, que en 5 µF son 0.2 V; con los 20 mV de la entrada, $v_o(1) = 0.22\,\text{V}$, el mismo valor que da la expresión.
Unidades: $v_s/(RC)$ está en V/s, así que $0.2t$ es una tensión con $t$ en segundos.
