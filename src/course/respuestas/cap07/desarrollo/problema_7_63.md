*Planteo.*
En la figura 7.128, la fuente $10u(-t)\,\text{V}$ ($+$ arriba) alimenta por el resistor de 5 Ω el nodo superior $a$, del que bajan el resistor de 20 Ω y el inductor de 0.5 H; $i$ es la corriente que llega al inductor y baja por él, y $v$ su tensión ($+$ arriba).
La fuente vale 10 V para $t < 0$ y 0 para $t > 0$; se pide $v$ e $i$.

*Ecuaciones.*
Para $t < 0$, en cd, el inductor es un cortocircuito: $v = 0$, por el de 20 Ω no circula corriente e $i = 10/5\,\text{A}$.
Para $t > 0$ la fuente apagada es un cortocircuito, y el inductor ve los dos resistores en paralelo:

$$
R_{Th} = 5 \parallel 20 = 4\,\Omega,
\qquad
\tau = \frac{0.5}{4},
\qquad
v = L\,\frac{di}{dt}
$$

*Solución.*

$$
i = 2\,\text{A},\ v = 0\quad (t < 0)
$$

$$
\tau = 0.125\,\text{s},
\qquad
i(t) = 2e^{-8t}\,\text{A},
\qquad
v(t) = 0.5 \cdot (-16)e^{-8t} = -8e^{-8t}\,\text{V}\quad (t > 0)
$$

*Verificación.*
Para $t > 0$ la corriente $i$ sale del inductor por abajo y vuelve a $a$ por los 4 Ω equivalentes, así que $v = -4i = -8e^{-8t}\,\text{V}$.
Balance de energía: el inductor guarda $\tfrac{1}{2} \cdot 0.5 \cdot 2^2 = 1\,\text{J}$, y los resistores disipan $\int_0^\infty 4 \cdot 4e^{-16t}\,dt = 1\,\text{J}$.
