*Planteo.*
La fuente de 3 A sube hasta el nodo izquierdo $L$, del que baja el resistor de 10 Ω y sale el de 8 Ω hacia el nodo central $M$.
De $M$ baja el resistor de 6 Ω y sale el de 3 Ω hacia la fuente de 15 V, con el $+$ arriba.
Se pide la corriente y la potencia del resistor de 8 Ω, que se conserva sin transformar.

*Ecuaciones.*
La fuente de 3 A con 10 Ω en paralelo pasa a una fuente de 30 V en serie con 10 Ω; con el resistor de 8 Ω queda una rama de 30 V y 18 Ω que llega a $M$.
La fuente de 15 V con 3 Ω en serie pasa a $15/3 = 5\,\text{A}$ hacia $M$, con 3 Ω en paralelo.
LCK en $M$:

$$
\frac{v_M - 30}{18} + \frac{v_M}{6} + \frac{v_M}{3} = 5
\quad\Rightarrow\quad
v_M \left(\frac{1}{18} + \frac{1}{6} + \frac{1}{3}\right) = \frac{30}{18} + 5
$$

*Solución.*
El coeficiente vale $10/18 = 0.5556\,\text{S}$ y el lado derecho $120/18 = 6.6667\,\text{A}$, así que $v_M = 12\,\text{V}$.
La corriente de la rama de 18 Ω, que es la del resistor de 8 Ω, y su potencia son

$$
i_{8\Omega} = \frac{30 - 12}{18} = 1\,\text{A},
\qquad
p_{8\Omega} = 8 \cdot 1^2 = 8\,\text{W}
$$

*Verificación.*
En el circuito original, con $v_M = 12\,\text{V}$, la LCK en $L$ da $3 = v_L/10 + (v_L - 12)/8$, es decir $1.8\,v_L = 36$ y $v_L = 20\,\text{V}$; por el resistor de 8 Ω pasan $(20 - 12)/8 = 1\,\text{A}$.
LCK en $M$: llegan 1 A por el resistor de 8 Ω y $(15 - 12)/3 = 1\,\text{A}$ por el de 3 Ω, y bajan $12/6 = 2\,\text{A}$ por el de 6 Ω.
