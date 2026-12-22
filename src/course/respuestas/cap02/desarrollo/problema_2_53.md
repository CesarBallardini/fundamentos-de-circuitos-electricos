*Planteo.*
Se pide $R_{ab}$ en las dos redes.
En a), el de 20 Ω une $a$ con el nodo $A$; se llaman $P$ y $Q$ a los extremos superior e inferior del resistor de 10 Ω y $C$ al nodo de la derecha, del que el de 80 Ω baja hasta $b$.
Las ramas son: 30 Ω de $A$ a $P$, 60 Ω de $A$ a $Q$, 10 Ω de $P$ a $Q$, 40 Ω de $P$ a $C$ y 50 Ω de $Q$ a $C$.
En b), todos los resistores son de 30 Ω: un triángulo con vértice superior en $a$ y vértices inferiores $b$ (izquierda) y $D$ (derecha), cuyos lados están partidos en sus puntos medios $L$ (lado izquierdo), $R$ (lado derecho) y $M$ (base), y un triángulo interior une $L$, $R$ y $M$.

*Ecuaciones.*
En a), la delta $A$–$P$–$Q$ ($R_a = 10\,\Omega$ entre $P$ y $Q$, $R_b = 60\,\Omega$ entre $Q$ y $A$, $R_c = 30\,\Omega$ entre $A$ y $P$; suma 100 Ω) pasa a una estrella:

$$
R_A = \frac{60 \cdot 30}{100},
\qquad
R_P = \frac{30 \cdot 10}{100},
\qquad
R_Q = \frac{10 \cdot 60}{100},
\qquad
R_{ab} = 20 + R_A + (R_P + 40) \parallel (R_Q + 50) + 80
$$

En b), la red no se reduce en serie-paralelo; se resuelve por análisis nodal con $b$ como referencia y 1 A inyectado en $a$.
Con todas las conductancias iguales a $1/30\,\text{S}$, cada ecuación multiplicada por 30 queda:

$$
\begin{aligned}
a:\quad & 2v_a - v_L - v_R = 30 \\
L:\quad & 4v_L - v_a - v_R - v_M = 0 \\
R:\quad & 4v_R - v_a - v_L - v_M - v_D = 0 \\
M:\quad & 4v_M - v_L - v_R - v_D = 0 \\
D:\quad & 2v_D - v_R - v_M = 0
\end{aligned}
$$

*Solución.*
En a), $R_A = 18\,\Omega$, $R_P = 3\,\Omega$ y $R_Q = 6\,\Omega$; las dos ramas valen 43 Ω y 56 Ω, en paralelo $2408/99 = 24.3232\,\Omega$:

$$
R_{ab} = 20 + 18 + 24.3232 + 80 = 142.32\,\Omega
$$

En b), el sistema da $v_a = 100/3$, $v_L = v_D = 50/3$, $v_R = 20$ y $v_M = 40/3\,\text{V}$, de modo que

$$
R_{ab} = \frac{v_a}{1\,\text{A}} = 33.33\,\Omega = \frac{10}{9} \cdot 30\,\Omega
$$

*Verificación.*
En a), por análisis nodal con 1 A de $a$ a $b$: $v_C = 80$, $v_P = 102.626$, $v_Q = 101.717$ y $v_A = 122.323\,\text{V}$.
En $P$ llegan $(122.323 - 102.626)/30 = 0.6566\,\text{A}$ y salen $(102.626 - 101.717)/10 + (102.626 - 80)/40 = 0.0909 + 0.5657 = 0.6566\,\text{A}$; $v_a = 122.323 + 20 = 142.32\,\text{V}$.
En b), balance de potencia: con 1 A la fuente de prueba entrega $33.33\,\text{W}$.
Las tensiones de los nueve resistores son 50/3 V ($a$–$L$ y $L$–$b$), 40/3 V ($a$–$R$ y $b$–$M$), 10/3 V ($R$–$D$, $M$–$D$, $L$–$R$ y $L$–$M$) y 20/3 V ($R$–$M$), y absorben

$$
\frac{2 \cdot 2500 + 2 \cdot 1600 + 4 \cdot 100 + 400}{9 \cdot 30} = \frac{9000}{270} = 33.33\,\text{W}
$$
