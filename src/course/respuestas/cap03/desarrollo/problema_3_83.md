*Planteo.*
Cada línea de la lista da un elemento y sus dos nodos; el nodo 0 es la referencia.
El esquema del bloque es el circuito trazado: la fuente de 20 V va del nodo 1 a tierra con el terminal $+$ en 1 (fija $v_1 = 20\,\text{V}$); $R_1 = 20\,\Omega$ une los nodos 1 y 2; del nodo 2 bajan $R_2 = 50\,\Omega$ y la fuente de 2 A, y sale $R_3 = 70\,\Omega$ hacia el nodo 3, que tiene $R_4 = 30\,\Omega$ a tierra.
En SPICE, una fuente de corriente `I_IS 2 0` lleva la corriente del primer nodo al segundo por dentro de la fuente: saca 2 A del nodo 2 hacia tierra.
Como por el nodo 3 sólo pasan $R_3$ y $R_4$, que están en serie, del nodo 2 a tierra hay una rama de $70 + 30 = 100\,\Omega$ y la única incógnita es $v_2$.

*Ecuaciones.*
LCK en el nodo 2, con las corrientes que salen:

$$
\frac{v_2 - 20}{20} + \frac{v_2}{50} + \frac{v_2}{100} + 2 = 0
$$

*Solución.*
Multiplicada por 100: $5v_2 - 100 + 2v_2 + v_2 + 200 = 0$, es decir $8v_2 = -100$ y

$$
v_2 = -12.5\,\text{V}
$$

El divisor de la serie da además $v_3 = v_2 \cdot 30/100 = -3.75\,\text{V}$.

*Verificación.*
Corrientes: por $R_1$ pasan $(20 + 12.5)/20 = 1.625\,\text{A}$ del nodo 1 al 2; por $R_2$ suben $12.5/50 = 0.25\,\text{A}$ desde tierra y por la serie $R_3$–$R_4$, $12.5/100 = 0.125\,\text{A}$.
Al nodo 2 llegan $1.625 + 0.25 + 0.125 = 2\,\text{A}$, los que saca la fuente.
Balance de potencia: la fuente de 20 V entrega $20 \cdot 1.625 = 32.5\,\text{W}$ y la de 2 A, que lleva su corriente de $-12.5\,\text{V}$ a 0 V, entrega $2 \cdot 12.5 = 25\,\text{W}$; los resistores absorben $52.81 + 3.125 + 1.094 + 0.469 = 57.5\,\text{W}$.
La simulación de la pestaña SPICE de la caja de código da el mismo $v_2$.
