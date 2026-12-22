*Planteo.*
Es el circuito de la figura 4.111 (problema 4.44): la fuente de 24 V (con el $+$ arriba), el resistor de 3 Ω hasta el nodo $m$, el de 4 Ω de $m$ al terminal $b$, el de 5 Ω de $b$ al terminal $c$ (la línea inferior) y el de 2 Ω hasta el $-$ de la fuente forman un lazo.
De $m$ sale el resistor de 1 Ω hacia el terminal $a$, y la fuente de 2 A sube de $c$ a $b$; $c$ es la referencia.
El libro pide PSpice; se usa ngspice, con $V_{Th}$ de circuito abierto y $R_{Th} = v_{ca}/i_{cc}$ en cada par de terminales.

*Ecuaciones.*
A circuito abierto, con $i$ en el sentido de la fuente de 24 V, por el resistor de 5 Ω circulan $i + 2$:

$$
24 = 3i + 4i + 5(i + 2) + 2i
$$

y $v_a - v_b = 4i$, $v_b = 5(i + 2)$.
a) Con $a$ unido a $b$, el resistor de 1 Ω queda en paralelo con el de 4 Ω ($0.8\,\Omega$) y el lazo da $24 = 3i + 0.8i + 5(i + 2) + 2i$; por el de 1 Ω pasa $i \cdot 4/5$.
b) Con $b$ unido a $c$, el de 5 Ω y la fuente de 2 A quedan en cortocircuito: $24 = 3i + 4i + 2i$, y por el cortocircuito pasan $i + 2$.

*Solución.*
A circuito abierto $i = 1\,\text{A}$, $v_a - v_b = 4\,\text{V}$ y $v_b = 15\,\text{V}$.
a) $10.8\,i = 14$, $i = 1.29630\,\text{A}$ e $i_{cc} = 1.03704\,\text{A}$:

$$
V_{Th} = 4\,\text{V},
\qquad
R_{Th} = \frac{4}{1.03704} = 3.85714\,\Omega
$$

b) $i = 24/9 = 2.66667\,\text{A}$ e $i_{cc} = 4.66667\,\text{A}$:

$$
V_{Th} = 15\,\text{V},
\qquad
R_{Th} = \frac{15}{4.66667} = 3.21429\,\Omega
$$

*Verificación con ngspice.*
La netlist de la caja simula cuatro copias: abiertas, dan $v(a) - v(b) = 19 - 15 = 4\,\text{V}$ y $v(b) = 15\,\text{V}$; con 1 A inyectado entre $b$ y $a$, $v(a) - v(b)$ sube a $21.42857 - 13.57143 = 7.85714\,\text{V}$, y con 1 A inyectado en $b$, $v(b)$ sube a $18.21429\,\text{V}$.
Los aumentos, $3.85714\,\Omega$ y $3.21429\,\Omega$, son las $R_{Th}$ de a) y b).
