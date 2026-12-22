*Planteo.*
La figura 5.73 es un amplificador no inversor: la fuente $v_s$ fija la entrada no inversora, la entrada inversora va a tierra por $R_1$ y a la salida por $R_2$.
La salida es el terminal $a$ y la tierra el terminal $b$.
Se pide el equivalente de Thevenin en $a$-$b$, con el amplificador ideal; para $R_{Th}$ se aplica una fuente de corriente de prueba $i_o$ y se calcula la tensión que produce.

*Ecuaciones.*
A circuito abierto, la tensión en $a$-$b$ es la salida del no inversor:

$$
V_{Th} = \left(1 + \frac{R_2}{R_1}\right) v_s
$$

Para $R_{Th}$ se apaga $v_s$ (la entrada no inversora queda a tierra) y se inyecta $i_o$ en $a$.
Con $v_n = v_p = 0$, por $R_1$ no circula corriente, y como la entrada inversora no toma corriente, tampoco por $R_2$:

$$
v_a = v_n + R_2 \cdot 0 = 0
$$

*Solución.*

$$
V_{Th} = \left(1 + \frac{R_2}{R_1}\right) v_s,
\qquad
R_{Th} = \frac{v_a}{i_o} = 0
$$

La corriente de prueba entra entera por la salida del amplificador, que mantiene la tensión fijada por la realimentación sea cual sea la corriente: el equivalente es una fuente de tensión ideal.

*Verificación.*
Con el modelo de ganancia finita, $A$ y resistencia de salida $R_o$, la prueba da $R_{Th} \approx R_o/(1 + A\beta)$ en paralelo con $R_1 + R_2$, con $\beta = R_1/(R_1 + R_2)$.
Con $R_o = 50\,\Omega$, $A = 2 \times 10^5$ y $R_1 = R_2$ ($\beta = 0.5$), resulta $50/100\,001 = 0.5\,\text{m}\Omega$, que tiende a cero cuando $A \to \infty$.
