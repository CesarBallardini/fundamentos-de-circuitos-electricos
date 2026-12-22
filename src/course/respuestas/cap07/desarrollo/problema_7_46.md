*Planteo.*
En la figura 7.113, la fuente de corriente $i_s = 5u(t)$ (flecha hacia arriba) y el resistor de 6 Ω están en paralelo entre el nodo superior izquierdo y la línea inferior; el resistor de 2 Ω une ese nodo con el capacitor de 0.25 F, con $v$ ($+$ arriba).
Se pide $v(t)$.

*Ecuaciones.*
Antes de $t = 0$ la fuente vale 0 y el capacitor está descargado: $v(0) = 0$.
Para $t > 0$, la transformación de fuente cambia los 5 A en paralelo con 6 Ω por 30 V en serie con 6 Ω, y el capacitor ve:

$$
V_{Th} = 5 \cdot 6,
\qquad
R_{Th} = 6 + 2,
\qquad
v(t) = V_{Th} + [v(0) - V_{Th}]\,e^{-t/\tau}
$$

*Solución.*

$$
V_{Th} = 30\,\text{V},
\qquad
R_{Th} = 8\,\Omega,
\qquad
\tau = 8 \cdot 0.25 = 2\,\text{s}
$$

$$
v(t) = 30 - 30e^{-t/2}\,\text{V}, \quad t > 0
$$

o, para todo $t$, $v(t) = 30(1 - e^{-t/2})\,u(t)\,\text{V}$.

*Verificación.*
En el circuito original, con $e = e^{-t/2}$: la corriente del capacitor es $C\,dv/dt = 0.25 \cdot 15e = 3.75e\,\text{A}$, y por el de 6 Ω bajan $5 - 3.75e$, con una tensión de $30 - 22.5e$.
Restando la caída en el de 2 Ω, $2 \cdot 3.75e = 7.5e$, queda $30 - 30e$, que es $v$.
