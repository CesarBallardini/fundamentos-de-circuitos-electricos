*Planteo.*
El puente tiene los vértices $L$ (izquierda), $T$ (arriba), $N$ (derecha) y $B$ (abajo): 80 Ω de $L$ a $T$, 20 Ω de $T$ a $N$, 10 Ω de $L$ a $B$ y 90 Ω de $B$ a $N$.
La fuente de 40 V une $L$ y $N$ por la diagonal horizontal, con el $+$ en $L$, y el resistor variable $R$ va de $T$ a $B$ por la derecha.
Se toma $N$ como referencia, así que $v_L = 40\,\text{V}$.

*Ecuaciones.*
Sin $R$, cada lado del puente es un divisor de tensión de la fuente:

$$
v_T = 40\,\frac{20}{80 + 20},
\qquad
v_B = 40\,\frac{90}{10 + 90},
\qquad
V_{Th} = v_T - v_B
$$

Con la fuente en cortocircuito, $L$ y $N$ quedan unidos, y entre $T$ y $B$ se ven $80 \parallel 20$ y $10 \parallel 90$ en serie:

$$
R_{Th} = 80 \parallel 20 + 10 \parallel 90
$$

*Solución.*
$v_T = 8\,\text{V}$, $v_B = 36\,\text{V}$, $V_{Th} = -28\,\text{V}$ y $R_{Th} = 16 + 9 = 25\,\Omega$.
a) $R = R_{Th} = 25\,\Omega$.
b)

$$
p_{\text{máx}} = \frac{V_{Th}^2}{4R_{Th}} = \frac{784}{100} = 7.84\,\text{W}
$$

*Verificación.*
Análisis nodal con $R = 25\,\Omega$ conectado: la LCK en $T$, $(40 - v_T)/80 = v_T/20 + (v_T - v_B)/25$, y en $B$, $(40 - v_B)/10 + (v_T - v_B)/25 = v_B/90$, da $v_T = 16.96\,\text{V}$ y $v_B = 30.96\,\text{V}$.
Sobre $R$ quedan 14 V, la mitad de $\lvert V_{Th} \rvert$, y absorbe $14^2/25 = 7.84\,\text{W}$.
