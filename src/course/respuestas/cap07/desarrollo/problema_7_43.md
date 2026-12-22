*Planteo.*
En la figura 7.110, la fuente de 80 V, el resistor de 40 Ω y la llave llegan al nodo $a$, del que baja el capacitor de 3 F (tensión $v$, $+$ arriba); entre $a$ y la línea inferior está también la fuente de corriente dependiente $0.5i$, cuya flecha entra en $a$, y de $a$ sale el resistor de 30 Ω, seguido del de 50 Ω hacia la línea inferior, con $i$ hacia abajo.
La llave se abre en $t = 0$; se pide $i$ para $t < 0$ y $t > 0$.

*Ecuaciones.*
La rama de 30 Ω y 50 Ω tiene 80 Ω entre $a$ y la línea inferior, así que $i = v/80$.
Para $t < 0$, en cd, el capacitor es un circuito abierto, y la LCK en $a$ es

$$
\frac{80 - v}{40} + 0.5i = i = \frac{v}{80}
$$

Para $t > 0$ la fuente de 80 V queda desconectada, y la LCK en $a$ da la ecuación del capacitor:

$$
C\,\frac{dv}{dt} = 0.5i - i = -\frac{v}{160}
$$

El capacitor ve una resistencia equivalente de $v/(0.5i) = 160\,\Omega$, el doble de la rama, porque la fuente dependiente devuelve la mitad de la corriente que sale por ella.

*Solución.*
Para $t < 0$: $(80 - v)/40 = v/160$, es decir, $320 - 4v = v$:

$$
v = 64\,\text{V},
\qquad
i = \frac{64}{80} = 0.8\,\text{A}
$$

Para $t > 0$, $\tau = 160 \cdot 3 = 480\,\text{s}$; la tensión del capacitor no salta, así que $i(0^+) = 0.8\,\text{A}$ y

$$
i(t) = 0.8e^{-t/480}\,\text{A}, \quad t > 0
$$

*Verificación.*
Balance de energía para $t > 0$: el capacitor entrega $\tfrac{1}{2} \cdot 3 \cdot 64^2 = 6144\,\text{J}$, y la fuente dependiente entrega $v \cdot 0.5i = 40i^2$, en total $\int_0^\infty 40 \cdot 0.64\,e^{-t/240}\,dt = 6144\,\text{J}$.
La rama de 80 Ω disipa $\int_0^\infty 80 \cdot 0.64\,e^{-t/240}\,dt = 12\,288\,\text{J}$, que es la suma de las dos.
