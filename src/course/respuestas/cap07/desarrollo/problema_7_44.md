*Planteo.*
En la figura 7.111, el polo común de la llave lleva, por el resistor de 6 Ω, al nodo superior derecho, del que bajan el resistor de 3 Ω y el capacitor de 2 F, con $i$ hacia abajo.
En la posición $a$ la llave toma la fuente de 30 V; en la posición $b$, la de 12 V.
Estuvo en $a$ mucho tiempo y pasa a $b$ en $t = 0$; se pide $i(t)$ para $t > 0$.
Se llama $v$ a la tensión del capacitor, con el $+$ arriba.

*Ecuaciones.*
En cd el capacitor es un circuito abierto y $v$ es la salida del divisor de 6 Ω y 3 Ω de cada fuente:

$$
v(0) = 30 \cdot \frac{3}{6 + 3},
\qquad
v(\infty) = 12 \cdot \frac{3}{6 + 3}
$$

Con la fuente en cortocircuito, el capacitor ve 6 Ω en paralelo con 3 Ω:

$$
\tau = (6 \parallel 3) \cdot 2,
\qquad
i = C\,\frac{dv}{dt}
$$

*Solución.*

$$
v(0) = 10\,\text{V},
\qquad
v(\infty) = 4\,\text{V},
\qquad
\tau = 2 \cdot 2 = 4\,\text{s}
$$

$$
v(t) = 4 + 6e^{-t/4}\,\text{V},
\qquad
i(t) = 2 \cdot \left(-\frac{6}{4}\right)e^{-t/4} = -3e^{-t/4}\,\text{A}, \quad t > 0
$$

La corriente es negativa: el capacitor se descarga, y su corriente sube.

*Verificación.*
En $t = 0^+$, el nodo está a 10 V: por el de 6 Ω llegan $(12 - 10)/6 = 0.3333\,\text{A}$, por el de 3 Ω bajan $10/3 = 3.3333\,\text{A}$, y el capacitor aporta la diferencia, $0.3333 - 3.3333 = -3\,\text{A}$, que es $i(0^+)$.
LCK para todo $t > 0$, con $e = e^{-t/4}$: $(12 - v)/6 = 1.3333 - e$ y $v/3 + i = 1.3333 + 2e - 3e = 1.3333 - e$.
