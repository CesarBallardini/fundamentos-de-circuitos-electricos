*Planteo.*
En la figura 12.72, una línea de cuatro hilos ($a$, $b$, $c$ y el neutro $d$) con 120 V eficaces de fase alimenta un motor balanceado de 260 kVA con fp 0.85 en atraso, conectado a $a$, $b$ y $c$, y tres grupos de focos (fp 1) de cada línea al neutro: 24 kW en $a$, 15 kW en $b$ y 9 kW en $c$.
Se piden a) la lectura de un wattímetro en cada línea, con su bobina de tensión al neutro, y b) la corriente del neutro.

*Ecuaciones.*
El motor balanceado toma $P_m = 260 \cdot 0.85 = 221\,\text{kW}$, un tercio por fase; cada wattímetro lee la potencia activa de su fase, la del motor más la de sus focos.
Con secuencia abc y $\mathbf{V}_{an} = 120\angle 0^\circ\,\text{V}$, las corrientes del motor suman cero, así que por el neutro vuelve sólo la suma de las corrientes de los focos, $\mathbf{I}_k = (P_k/\mathbf{V}_{kn})^* = (P_k/120)\angle\theta_k$:

$$
W_k = \frac{P_m}{3} + P_k, \qquad \mathbf{I}_n = \frac{24000}{120}\angle 0^\circ + \frac{15000}{120}\angle -120^\circ + \frac{9000}{120}\angle 120^\circ
$$

*Solución.*
a) $P_m/3 = 73666.7\,\text{W}$, así que

$$
W_a = 73666.7 + 24000 = 97666.7\,\text{W}, \qquad W_b = 88666.7\,\text{W}, \qquad W_c = 82666.7\,\text{W}
$$

b) Las corrientes de los focos son 200, 125 y 75 A, en fase con su tensión:

$$
\mathbf{I}_n = 200 + (-62.5 - j108.253) + (-37.5 + j64.9519) = 100 - j43.3013 = 108.972\angle -23.4132^\circ\,\text{A}
$$

contada de la carga hacia la fuente.

*Verificación.*
La suma de las lecturas, 269 kW, es la potencia activa total: 221 kW del motor y 48 kW de los focos.
Las corrientes del motor tienen todas el módulo $260000/(3 \cdot 120) = 722.222\,\text{A}$ y desfasajes de 120°, por eso no aportan nada al neutro.
