*Planteo.*
La fuente de 3 mA sube por la izquierda hasta el nodo $T$.
De $T$ salen dos ramas que llegan las dos al nodo derecho $R$: el resistor de 4 kΩ por arriba, y el de 2 kΩ en serie con la fuente dependiente $3v_o$, con el $+$ hacia $R$; se llama $m$ al nodo entre los dos.
De $R$ baja el resistor de 1 kΩ, sobre el que está $v_o$ con el $+$ arriba, hasta la línea inferior, donde vuelve la fuente de 3 mA.

*Ecuaciones.*
Las dos ramas de $T$ a $R$ forman un bloque con un solo terminal de entrada y uno de salida, así que la fuente de 3 mA, el bloque y el resistor de 1 kΩ están en serie: la LCK en $T$ y en $R$ da

$$
3\,\text{mA} = i_{4\text{k}} + i_{2\text{k}} = \frac{v_o}{1\,\text{k}\Omega}
$$

sea cual sea el reparto entre las dos ramas, que es lo único que depende de la fuente dependiente.

*Solución.*

$$
v_o = 3\,\text{mA} \cdot 1\,\text{k}\Omega = 3\,\text{V}
$$

*Verificación.*
Se calcula el reparto con la fuente dependiente: $v_m = v_o - 3v_o = -6\,\text{V}$, y la LCK en $T$ es $3 = (v_T - 3)/4 + (v_T + 6)/2$ (en mA, con tensiones en volts), de donde $3v_T = 3$ y $v_T = 1\,\text{V}$.
Por el resistor de 4 kΩ circulan $(1 - 3)/4 = -0.5\,\text{mA}$ y por el de 2 kΩ, $(1 + 6)/2 = 3.5\,\text{mA}$: suman los 3 mA.
Balance de potencia: la fuente de 3 mA entrega $1 \cdot 3 = 3\,\text{mW}$ y la dependiente, recorrida de $-$ a $+$ por 3.5 mA, $9 \cdot 3.5 = 31.5\,\text{mW}$; los resistores absorben $4 \cdot 0.5^2 + 2 \cdot 3.5^2 + 1 \cdot 3^2 = 1 + 24.5 + 9 = 34.5\,\text{mW}$.
