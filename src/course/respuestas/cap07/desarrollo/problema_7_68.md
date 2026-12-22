*Planteo.*
En la figura 7.133, la fuente de 4 V ($+$ arriba) se conecta en $t = 0$, por la llave, a la entrada no inversora del amplificador operacional.
La entrada inversora va a tierra por un resistor de 10 kΩ y a la salida por otro de 10 kΩ; de la salida baja el capacitor de 25 µF, cuya tensión es $v_o$ ($+$ arriba).
Se pide $v_o$ para $t > 0$.

*Ecuaciones.*
Es un amplificador no inversor de ganancia

$$
1 + \frac{10\,\text{k}\Omega}{10\,\text{k}\Omega} = 2
$$

Con el amplificador ideal, la salida es una fuente de tensión ideal $v_o = 2v_+$, cualquiera sea la corriente que entregue; el capacitor está en paralelo con esa fuente y no forma una constante de tiempo con ningún resistor.

*Solución.*
Para $t > 0$, $v_+ = 4\,\text{V}$ y

$$
v_o(t) = 2 \cdot 4 = 8\,\text{V}, \quad t > 0
$$

El valor se alcanza en $t = 0^+$: antes, con la entrada sin fuente, valía 0.

*Verificación.*
La entrada inversora queda en $8 \cdot 10/(10 + 10) = 4\,\text{V}$, igual a la no inversora, como exige el amplificador ideal.
Con $v_o$ constante, la corriente del capacitor es nula para $t > 0$, y la salida sólo entrega $8/20\,\text{k}\Omega = 0.4\,\text{mA}$ al divisor de realimentación; la carga $25\,\mu\text{F} \cdot 8\,\text{V} = 0.2\,\text{mC}$ entra en el instante de cerrar la llave.
