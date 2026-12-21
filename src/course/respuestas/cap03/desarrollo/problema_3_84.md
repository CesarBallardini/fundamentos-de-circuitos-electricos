*Planteo.*
El circuito es un modelo de transistor con dos partes que sólo se comunican por las fuentes dependientes.
En la entrada, la fuente de 3 mV ($+$ arriba), el resistor de 4 kΩ y la fuente dependiente $v_o/100$ ($+$ arriba) forman un lazo; $I_o$ circula por el resistor de derecha a izquierda, desde la fuente dependiente hacia la de 3 mV.
En la salida, la fuente dependiente $50I_o$ inyecta corriente en el nodo superior, sobre el que se mide $v_o$, y el resistor de 20 kΩ la lleva a tierra.

*Ecuaciones.*
LTK en el lazo de entrada, en el sentido de $I_o$, y LCK en el nodo de salida:

$$
I_o = \frac{v_o/100 - 3\,\text{mV}}{4\,\text{k}\Omega},
\qquad
v_o = 50 I_o \cdot 20\,\text{k}\Omega = 10^{6}\, I_o
$$

*Solución.*
Con $v_o/100 = 10^{4} I_o$, la ecuación de entrada queda $4000\, I_o = 10^{4} I_o - 0.003$, es decir $6000\, I_o = 0.003$:

$$
I_o = 0.5\,\mu\text{A},
\qquad
v_o = 10^{6} \cdot 0.5 \times 10^{-6} = 0.5\,\text{V}
$$

*Verificación.*
Sustitución: la fuente dependiente de entrada vale $0.5/100 = 5\,\text{mV}$, y por el resistor de 4 kΩ circulan $(5 - 3)\,\text{mV}/4\,\text{k}\Omega = 0.5\,\mu\text{A}$ hacia la fuente de 3 mV, que es $I_o$.
Balance de potencia en la entrada: la fuente $v_o/100$ entrega $5\,\text{mV} \cdot 0.5\,\mu\text{A} = 2.5\,\text{nW}$; la de 3 mV, que recibe $I_o$ por su terminal $+$, absorbe 1.5 nW, y el resistor, $4000 \cdot (0.5 \times 10^{-6})^2 = 1\,\text{nW}$.
En la salida, la fuente $50 I_o = 25\,\mu\text{A}$ entrega $0.5 \cdot 25 \times 10^{-6} = 12.5\,\mu\text{W}$ y el resistor absorbe $0.5^2/20000 = 12.5\,\mu\text{W}$.
