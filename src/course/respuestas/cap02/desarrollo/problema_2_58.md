*Planteo.*
La fuente $V_s$ alimenta, a través del resistor de 40 Ω, la bombilla y el resistor de 80 Ω, que están en paralelo.
La bombilla tiene que trabajar en sus valores nominales: 120 V y 0.75 A.
Se pide $V_s$; las corrientes se toman en el sentido en que salen del terminal $+$ de la fuente.

*Ecuaciones.*
El paralelo tiene 120 V, así que el de 80 Ω lleva $120/80$; la LCK en el nodo superior da la corriente $i$ del resistor de 40 Ω, y la LTK en la malla de la fuente da $V_s$:

$$
i = 0.75 + \frac{120}{80},
\qquad
V_s = 40\,i + 120
$$

*Solución.*

$$
i = 0.75 + 1.5 = 2.25\,\text{A},
\qquad
V_s = 40 \cdot 2.25 + 120 = 90 + 120 = 210\,\text{V}
$$

*Verificación.*
Con la bombilla representada por su resistencia nominal, $120/0.75 = 160\,\Omega$, el paralelo vale $160 \parallel 80 = 53.333\,\Omega$ y el divisor de tensión da $210 \cdot 53.333/93.333 = 120\,\text{V}$ sobre la bombilla.
Balance de potencia: la fuente entrega $210 \cdot 2.25 = 472.5\,\text{W}$; el de 40 Ω absorbe $40 \cdot 2.25^2 = 202.5\,\text{W}$, la bombilla $120 \cdot 0.75 = 90\,\text{W}$ y el de 80 Ω $120^2/80 = 180\,\text{W}$, en total 472.5 W.
