*Planteo.*
En la figura 5.72 las entradas $v_1$ y $v_2$ llegan, por $R_1$ y $R_2$, a un nodo común $v_\text{en}$, que es la entrada no inversora.
La entrada inversora va a tierra por $R_3$ y a la salida por $R_4$.
Se pide $v_o$ en función de $v_1$ y $v_2$, con el amplificador ideal.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que la LCK en $v_\text{en}$ es

$$
\frac{v_1 - v_\text{en}}{R_1} + \frac{v_2 - v_\text{en}}{R_2} = 0
$$

El resto es un amplificador no inversor: $v_o = (1 + R_4/R_3)\,v_\text{en}$.

*Solución.*
De la LCK (teorema de Millman):

$$
v_\text{en} = \frac{v_1/R_1 + v_2/R_2}{1/R_1 + 1/R_2} = \frac{R_2 v_1 + R_1 v_2}{R_1 + R_2}
$$

$$
v_o = \left(1 + \frac{R_4}{R_3}\right)\frac{R_2 v_1 + R_1 v_2}{R_1 + R_2}
$$

*Verificación.*
Con $v_1 = v_2 = v$, por $R_1$ y $R_2$ no circula corriente, $v_\text{en} = v$ y la fórmula da $(1 + R_4/R_3)\,v$, el no inversor.
Con $R_1 \to \infty$ la entrada $v_1$ queda desconectada y la fórmula tiende a $(1 + R_4/R_3)\,v_2$.
Con $R_1 = R_2$, $v_\text{en}$ es el promedio de las dos entradas.
