*Planteo.*
En la figura 5.80 la fuente de 5 mV alimenta el vértice izquierdo de un puente; el vértice derecho va a tierra.
La rama superior tiene 10 kΩ y 30 kΩ, con el vértice superior (tensión $v_t$) entre ellos; la inferior, 40 kΩ y 60 kΩ, con el vértice inferior ($v_b$).
El vértice superior va por 20 kΩ a la entrada inversora, que tiene 80 kΩ a la salida; el inferior va por 20 kΩ a la entrada no inversora, que tiene 80 kΩ a tierra.
Se pide $v_o$, con el amplificador ideal; los resistores de 20 kΩ cargan el puente, así que sus vértices no quedan en las tensiones de vacío.

*Ecuaciones.*
La entrada no inversora no toma corriente: el divisor de 20 kΩ y 80 kΩ da $v_p = 0.8\,v_b$, y la corriente que sale del vértice inferior por esa rama es $(v_b - v_p)/20 = v_b/100$ (en mA, con tensiones en mV y resistencias en kΩ).
LCK en el vértice inferior:

$$
\frac{5 - v_b}{40} = \frac{v_b}{60} + \frac{v_b}{100}
$$

Con $v_n = v_p$, LCK en el vértice superior y en la entrada inversora:

$$
\frac{5 - v_t}{10} = \frac{v_t}{30} + \frac{v_t - v_n}{20},
\qquad
\frac{v_t - v_n}{20} = \frac{v_n - v_o}{80}
$$

*Solución.*
Del vértice inferior, $0.125 = v_b\,(1/40 + 1/60 + 1/100) = 0.0516667\,v_b$:

$$
v_b = 2.419355\,\text{mV},
\qquad
v_p = v_n = 0.8 \cdot 2.419355 = 1.935484\,\text{mV}
$$

Del vértice superior, $0.5 + v_n/20 = v_t\,(1/10 + 1/30 + 1/20)$:

$$
v_t = \frac{0.5 + 0.0967742}{0.183333} = 3.255132\,\text{mV}
$$

Y de la entrada inversora, $v_o = v_n - 4\,(v_t - v_n)$:

$$
v_o = 1.935484 - 4 \cdot 1.319648 = -3.3431\,\text{mV}
$$

*Verificación.*
Con los equivalentes de Thevenin de cada lado del puente: el superior es $5 \cdot 30/40 = 3.75\,\text{mV}$ detrás de $10 \parallel 30 = 7.5\,\text{k}\Omega$, y el inferior, $5 \cdot 60/100 = 3\,\text{mV}$ detrás de $40 \parallel 60 = 24\,\text{k}\Omega$.
Queda un amplificador de diferencia con 27.5 kΩ y 44 kΩ de entrada: $v_p = 3 \cdot 80/124 = 1.935484\,\text{mV}$ y $v_o = (1 + 80/27.5)\,v_p - (80/27.5) \cdot 3.75 = 7.565982 - 10.909091 = -3.3431\,\text{mV}$, igual.
La netlist de la caja simula el circuito y da el mismo valor.
