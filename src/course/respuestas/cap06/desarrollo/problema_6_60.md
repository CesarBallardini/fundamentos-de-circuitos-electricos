*Planteo.*
Errata del enunciado: el símbolo de fuente de corriente lleva un valor en volts; se toma una fuente de tensión.
En la figura 6.82, la fuente de $4e^{-2t}\,\text{V}$ está en paralelo con los reactores de 3 H y 5 H; el de 5 H tiene $v_o$ ($+$ arriba) e $i_o$ hacia abajo, con $i_o(0) = 2\,\text{A}$.
Se piden $v_o(t)$ e $i_o(t)$ para $t > 0$.
Con una fuente de corriente faltaría la corriente inicial del reactor de 3 H para repartir la corriente; con la de tensión no hace falta.

*Ecuaciones.*
Los tres elementos están entre los mismos nodos, así que $v_o$ es la tensión de la fuente; la corriente del reactor es

$$
i_o(t) = i_o(0) + \frac{1}{L}\int_0^t v_o\,d\tau
$$

*Solución.*

$$
v_o(t) = 4e^{-2t}\,\text{V}
$$

$$
i_o(t) = 2 + \frac{1}{5}\int_0^t 4e^{-2\tau}\,d\tau = 2 + \frac{1}{5} \cdot 2\left(1 - e^{-2t}\right) = 2.4 - 0.4e^{-2t}\,\text{A}
$$

*Verificación.*
En $t = 0$, $i_o = 2.4 - 0.4 = 2\,\text{A}$, el dato.
Derivando: $5\,di_o/dt = 5 \cdot 0.8e^{-2t} = 4e^{-2t}\,\text{V}$, la tensión de la fuente.
Para $t \to \infty$ la corriente tiende a 2.4 A: el área de tensión que recibe el reactor, $\int_0^\infty v_o\,dt = 2\,\text{V·s}$, la deja $2/5 = 0.4\,\text{A}$ por encima del valor inicial.
