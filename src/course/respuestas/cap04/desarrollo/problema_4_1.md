*Planteo.*
La fuente de 1 V alimenta, a través del resistor de 1 Ω, el nodo superior central, del que bajan el resistor de 8 Ω y la rama serie de 5 Ω y 3 Ω; $i_o$ baja por el resistor de 3 Ω.
Se llama $v_1$ a la tensión del nodo central respecto de la línea inferior.
Se resuelve con 1 V y la respuesta a 10 V sale de la linealidad: en un circuito lineal sin otras fuentes, toda corriente es proporcional a la tensión de la fuente.

*Ecuaciones.*
La rama de 5 Ω y 3 Ω suma 8 Ω y queda en paralelo con el resistor de 8 Ω; la resistencia que ve la fuente es

$$
R_{eq} = 1 + \frac{8 \cdot 8}{8 + 8} = 1 + 4 = 5\,\Omega
$$

*Solución.*
Con 1 V la fuente entrega $1/5 = 0.2\,\text{A}$, que se reparten en partes iguales entre las dos ramas de 8 Ω:

$$
i_o = \frac{0.2}{2} = 0.1\,\text{A}
$$

Con 10 V, por linealidad, todas las corrientes se multiplican por 10:

$$
i_o = 10 \cdot 0.1 = 1\,\text{A}
$$

*Verificación.*
Con 1 V, la tensión del nodo central es $v_1 = 1 - 1 \cdot 0.2 = 0.8\,\text{V}$; por el resistor de 8 Ω bajan $0.8/8 = 0.1\,\text{A}$ y por la rama de 5 Ω y 3 Ω otros $0.8/8 = 0.1\,\text{A}$, que suman los 0.2 A de la fuente.
Balance de potencia con 1 V: la fuente entrega $1 \cdot 0.2 = 0.2\,\text{W}$ y los resistores absorben $1 \cdot 0.2^2 + 8 \cdot 0.1^2 + (5 + 3) \cdot 0.1^2 = 0.04 + 0.08 + 0.08 = 0.2\,\text{W}$.
