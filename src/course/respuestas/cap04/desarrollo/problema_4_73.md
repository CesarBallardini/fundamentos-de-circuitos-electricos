*Planteo.*
El puente tiene los vértices $T$ (arriba), $L$ (izquierda), $N$ (derecha) y $B$ (abajo): 10 Ω de $T$ a $L$, 25 Ω de $T$ a $N$, 20 Ω de $L$ a $B$ y 5 Ω de $N$ a $B$.
La fuente de 60 V tiene el $+$ unido a $T$ y el $-$ unido a $B$, que se toma como referencia; el resistor variable $R$ va de $L$ a $N$.

*Ecuaciones.*
Sin $R$, cada lado es un divisor de la fuente:

$$
v_L = 60\,\frac{20}{10 + 20},
\qquad
v_N = 60\,\frac{5}{25 + 5},
\qquad
V_{Th} = v_L - v_N
$$

Con la fuente en cortocircuito, $T$ y $B$ quedan unidos:

$$
R_{Th} = 10 \parallel 20 + 25 \parallel 5
$$

*Solución.*
$v_L = 40\,\text{V}$ y $v_N = 10\,\text{V}$:

$$
V_{Th} = 30\,\text{V},
\qquad
R = R_{Th} = 6.6667 + 4.1667 = 10.8333\,\Omega,
\qquad
p_{\text{máx}} = \frac{30^2}{4 \cdot 10.8333} = 20.7692\,\text{W}
$$

*Verificación.*
Análisis nodal con $R = 10.8333\,\Omega$ conectado: la LCK en $L$, $(60 - v_L)/10 = v_L/20 + (v_L - v_N)/R$, y en $N$, $(60 - v_N)/25 + (v_L - v_N)/R = v_N/5$, da $v_L = 30.7692\,\text{V}$ y $v_N = 15.7692\,\text{V}$.
Sobre $R$ quedan 15 V, la mitad de $V_{Th}$, y absorbe $15^2/10.8333 = 20.7692\,\text{W}$.
