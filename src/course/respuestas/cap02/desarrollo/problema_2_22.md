*Planteo.*
Se toma como referencia el conductor inferior y se llaman $TL$ al nodo superior izquierdo y $M$ al nodo superior derecho.
El resistor de 6 Ω baja de $TL$ a la referencia; el de 4 Ω une $TL$ con $M$, y su tensión es $V_o$, con el $+$ en $TL$.
La fuente de 10 A y la fuente de corriente controlada por tensión $2V_o$ inyectan corriente en $M$ desde la referencia.
Toda la corriente que llega a $M$ por las fuentes vuelve a la referencia por el camino del resistor de 4 Ω y el de 6 Ω.

*Ecuaciones.*
LCK en $M$: la corriente $10 + 2V_o$ recorre el resistor de 4 Ω de $M$ hacia $TL$, en contra de la polaridad de $V_o$, así que por la ley de Ohm

$$
V_o = -4\,(10 + 2V_o)
$$

*Solución.*
$V_o + 8V_o = -40$, es decir

$$
V_o = -\frac{40}{9} = -4.4444\,\text{V}
$$

La corriente del camino de los resistores es $10 + 2V_o = 10 - 8.8889 = 1.1111\,\text{A}$, y la tensión de $M$ es la caída en los dos resistores en serie, $v_M = 10 \cdot 1.1111 = 11.111\,\text{V}$.
La fuente controlada inyecta $2V_o = -8.8889\,\text{A}$ en $M$, es decir, lleva 8.8889 A de $M$ a la referencia; la potencia que absorbe es

$$
p_{2V_o} = -v_M \cdot 2V_o = -11.111 \cdot (-8.8889) = 98.765\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente de 10 A entrega $11.111 \cdot 10 = 111.11\,\text{W}$; los resistores absorben $(4 + 6) \cdot 1.1111^2 = 12.346\,\text{W}$ y la fuente controlada 98.765 W: en total, 111.11 W.
Con el valor obtenido, $V_o = -4 \cdot 1.1111 = -4.4444\,\text{V}$, como exige el resistor de 4 Ω.
