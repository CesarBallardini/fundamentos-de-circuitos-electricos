*Planteo.*
El circuito es una sola malla: la fuente de 36 V (con el $+$ arriba), el resistor de 4 Ω, por el que $i_o$ circula hacia la derecha, y la fuente de tensión controlada por corriente $5i_o$ (con el $+$ arriba).
$i_o$ es la corriente de la malla en sentido horario, y controla la fuente dependiente.

*Ecuaciones.*
LTK en sentido horario:

$$
-36 + 4i_o + 5i_o = 0
$$

*Solución.*

$$
i_o = \frac{36}{4 + 5} = 4\,\text{A}
$$

La fuente controlada vale $5i_o = 20\,\text{V}$.

*Verificación.*
Balance de potencia: la fuente de 36 V entrega $36 \cdot 4 = 144\,\text{W}$; el resistor absorbe $4 \cdot 4^2 = 64\,\text{W}$ y la fuente controlada, en la que $i_o$ entra por el $+$, absorbe $20 \cdot 4 = 80\,\text{W}$: en total, 144 W.
Vista desde la fuente independiente, la fuente controlada se comporta como un resistor de $5\,\Omega$, porque su tensión es proporcional a la corriente que la atraviesa.
