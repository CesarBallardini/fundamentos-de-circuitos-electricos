*Planteo.*
Es el puente del problema de práctica 4.18 (figura 4.66), con los vértices $T$ (arriba), $L$ (izquierda), $N$ (derecha) y $B$ (abajo): 20 Ω de $T$ a $L$, 30 Ω de $T$ a $N$, 60 Ω de $L$ a $B$ y 40 Ω de $B$ a $N$.
El galvanómetro G, de 14 Ω, une $T$ y $B$, y la batería de 16 V une $L$ y $N$.
La figura no marca la polaridad de la batería; se da el módulo de la corriente.
Se toma $N$ como referencia y $v_L = 16\,\text{V}$; con la polaridad opuesta todas las tensiones cambian de signo y el módulo no cambia.

*Ecuaciones.*
LCK en $T$ y en $B$:

$$
\frac{v_T - 16}{20} + \frac{v_T}{30} + \frac{v_T - v_B}{14} = 0,
\qquad
\frac{v_B - 16}{60} + \frac{v_B}{40} + \frac{v_B - v_T}{14} = 0
$$

*Solución.*
El sistema da $v_T = 8.832\,\text{V}$ y $v_B = 7.936\,\text{V}$; por el resistor de 40 Ω circula

$$
i = \frac{7.936}{40} = 0.1984\,\text{A},
\qquad
p = 40 \cdot 0.1984^2 = 1.57450\,\text{W}
$$

*Verificación.*
Corrientes de rama: $(16 - 8.832)/20 = 0.3584\,\text{A}$ de $L$ a $T$, $8.832/30 = 0.2944\,\text{A}$ de $T$ a $N$, $(8.832 - 7.936)/14 = 0.064\,\text{A}$ por el galvanómetro, $(16 - 7.936)/60 = 0.1344\,\text{A}$ de $L$ a $B$ y 0.1984 A de $B$ a $N$; en $T$, $0.3584 = 0.2944 + 0.064$, y en $B$, $0.1344 + 0.064 = 0.1984$.
Balance de potencia: la batería entrega $16 \cdot (0.3584 + 0.1344) = 7.8848\,\text{W}$, y los cinco resistores absorben $20 \cdot 0.3584^2 + 30 \cdot 0.2944^2 + 14 \cdot 0.064^2 + 60 \cdot 0.1344^2 + 40 \cdot 0.1984^2 = 7.8848\,\text{W}$.
