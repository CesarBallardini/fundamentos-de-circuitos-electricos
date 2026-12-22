*Planteo.*
Se toma como referencia el conductor inferior y se llaman $A$ al nodo después del resistor de 10 Ω y $B$ al nodo después del de 24 Ω.
La fuente de 15 V (con el $+$ arriba) entrega la corriente $i$ por el resistor de 10 Ω.
De $A$ bajan el resistor de 25 Ω en serie con el paralelo de 60 Ω y 20 Ω, y sale el de 24 Ω hacia $B$; de $B$ bajan el de 20 Ω y la rama del de 50 Ω en serie con el de 30 Ω, cuya tensión es $V_o$ (con el $+$ arriba).
Se reduce la red desde la derecha y luego se aplican divisores de tensión.

*Ecuaciones.*

$$
R_B = 20 \parallel (50 + 30),
\qquad
R_A = \bigl(25 + 60 \parallel 20\bigr) \parallel \bigl(24 + R_B\bigr),
\qquad
i = \frac{15}{10 + R_A}
$$

$$
v_A = R_A\,i,
\qquad
v_B = v_A\,\frac{R_B}{24 + R_B},
\qquad
V_o = v_B\,\frac{30}{50 + 30}
$$

*Solución.*
$R_B = 20 \parallel 80 = 16\,\Omega$; las dos ramas de $A$ valen $25 + 15 = 40\,\Omega$ y $24 + 16 = 40\,\Omega$, así que $R_A = 20\,\Omega$.

$$
i = \frac{15}{30} = 0.5\,\text{A},
\qquad
v_A = 10\,\text{V},
\qquad
v_B = 10 \cdot \frac{16}{40} = 4\,\text{V},
\qquad
V_o = 4 \cdot \frac{30}{80} = 1.5\,\text{V}
$$

*Verificación.*
Las dos ramas de $A$ son iguales, así que cada una lleva 0.25 A; el paralelo de 60 Ω y 20 Ω tiene $0.25 \cdot 15 = 3.75\,\text{V}$, y en $B$ bajan $4/20 = 0.2\,\text{A}$ por el de 20 Ω y $4/80 = 0.05\,\text{A}$ por la rama de 50 Ω y 30 Ω, que suman los 0.25 A del de 24 Ω.
Balance de potencia: la fuente entrega $15 \cdot 0.5 = 7.5\,\text{W}$; los resistores absorben $2.5$ (10 Ω), $1.5625$ (25 Ω), $0.234375$ (60 Ω), $0.703125$ (20 Ω del paralelo), $1.5$ (24 Ω), $0.8$ (20 Ω de $B$), $0.125$ (50 Ω) y $0.075\,\text{W}$ (30 Ω), que suman 7.5 W.
