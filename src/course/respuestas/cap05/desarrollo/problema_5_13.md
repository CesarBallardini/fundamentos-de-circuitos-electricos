*Planteo.*
En la figura 5.52 la fuente de 1 V alimenta el divisor de 10 kΩ (arriba) y 90 kΩ (abajo), cuyo punto medio es la entrada no inversora.
La entrada inversora va a tierra por 50 kΩ y a la salida por 100 kΩ; la carga de 10 kΩ va de la salida a tierra.
Se piden $v_o$ e $i_o$, la corriente que sale del amplificador.
El amplificador es ideal.

*Ecuaciones.*
Sin corriente hacia la entrada no inversora, el divisor da

$$
v_p = 1 \cdot \frac{90}{10 + 90} = 0.9\,\text{V} = v_n
$$

El resto es un amplificador no inversor:

$$
v_o = \left(1 + \frac{100\,\text{k}\Omega}{50\,\text{k}\Omega}\right) v_p,
\qquad
i_o = \frac{v_o}{10\,\text{k}\Omega} + \frac{v_o - v_n}{100\,\text{k}\Omega}
$$

*Solución.*

$$
v_o = 3 \cdot 0.9 = 2.7\,\text{V}
$$

$$
i_o = \frac{2.7}{10} + \frac{2.7 - 0.9}{100} = 0.27 + 0.018 = 0.288\,\text{mA}
$$

*Verificación.*
LCK en la entrada inversora: por el resistor de 100 kΩ llegan $1.8/100 = 0.018\,\text{mA}$ y por el de 50 kΩ salen $0.9/50 = 0.018\,\text{mA}$.
Balance de potencia: la fuente entrega $1 \cdot 0.01 = 10\,\mu\text{W}$ y el amplificador $2.7 \cdot 0.288 = 777.6\,\mu\text{W}$; los resistores absorben $1 + 9 + 16.2 + 32.4 + 729 = 787.6\,\mu\text{W}$ (10 kΩ, 90 kΩ, 50 kΩ, 100 kΩ y la carga), igual a $10 + 777.6$.
