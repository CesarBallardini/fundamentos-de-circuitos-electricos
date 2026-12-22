*Planteo.*
En la figura 7.141, la fuente de 5 A (flecha hacia arriba) y el resistor de 4 Ω están en paralelo a la izquierda; la llave, que según el enunciado se abre en $t = 0$, los une con el nodo $b$, del que baja el resistor de 6 Ω.
El capacitor de 100 mF va de $b$ al nodo $c$, con $v$ ($+$ en $b$); de $c$ bajan el resistor de 20 Ω y sale el de 5 Ω hacia la fuente de 30 V ($+$ arriba).
Se pide $v(t)$ para $t > 0$ por simulación; se usa ngspice con la netlist de la caja de código.

*Ecuaciones.*
Análisis a mano, con el capacitor abierto en cd.
Antes: $v_b = 5 \cdot (4 \parallel 6) = 5 \cdot 2.4\,\text{V}$ y $v_c = 30 \cdot 20/(20 + 5)\,\text{V}$.
Después: el nodo $b$ queda sólo con el de 6 Ω, así que $v_b(\infty) = 0$, y $v_c(\infty)$ no cambia.
Con la fuente de 30 V en cortocircuito, el capacitor ve el de 6 Ω en serie con $20 \parallel 5$:

$$
R_{Th} = 6 + 4 = 10\,\Omega,
\qquad
\tau = 10 \cdot 0.1 = 1\,\text{s}
$$

En la netlist, la llave es un interruptor controlado por tensión que se abre en $t = 1\,\text{ns}$; el análisis `.tran` de 20 s mide $v(b) - v(c)$ en $1\,\mu\text{s}$, 0.5 s, 2 s y 20 s, y $\tau = (2 - 0.5)/\ln\{[v(0.5) - v(\infty)]/[v(2) - v(\infty)]\}$.

*Solución.*
A mano: $v(0) = 12 - 24 = -12\,\text{V}$ y $v(\infty) = 0 - 24 = -24\,\text{V}$:

$$
v(t) = -24 + 12e^{-t}\,\text{V}, \quad t > 0
$$

La simulación da $v(0^+) = -12.0\,\text{V}$, $v(0.5) = -16.7217\,\text{V}$, $v(2) = -22.376\,\text{V}$, $v(20) = -24.0\,\text{V}$ y $\tau = 0.99999\,\text{s}$.

*Verificación.*
La expresión analítica da $v(0.5) = -24 + 12e^{-0.5} = -16.7216\,\text{V}$ y $v(2) = -24 + 12e^{-2} = -22.3760\,\text{V}$, que coinciden con la simulación.
