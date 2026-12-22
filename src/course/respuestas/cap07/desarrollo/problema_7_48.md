*Planteo.*
En la figura 7.115, la fuente $u(-t)\,\text{A}$ (flecha hacia arriba) y el resistor de 10 Ω están en paralelo entre el nodo superior izquierdo $a$ y la línea inferior; de $a$ sale el resistor de 20 Ω hacia el capacitor de 0.1 F, con $v$ ($+$ arriba) y la corriente $i$ que entra por su terminal superior.
La fuente entrega 1 A para $t < 0$ y se anula para $t > 0$.
Se pide $v$ e $i$ para $t < 0$ y $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor es un circuito abierto: $i = 0$, por el de 20 Ω no circula corriente y los 1 A bajan por el de 10 Ω, así que $v = v_a = 1 \cdot 10$.
Para $t > 0$, la fuente de corriente apagada es un circuito abierto y el capacitor se descarga por los dos resistores en serie:

$$
R_{Th} = 20 + 10 = 30\,\Omega,
\qquad
\tau = 30 \cdot 0.1 = 3\,\text{s},
\qquad
i = C\,\frac{dv}{dt}
$$

*Solución.*
Para $t < 0$: $v = 10\,\text{V}$ e $i = 0$.
Para $t > 0$, con $v(0^+) = 10\,\text{V}$ y $v(\infty) = 0$:

$$
v(t) = 10e^{-t/3}\,\text{V},
\qquad
i(t) = 0.1 \cdot \left(-\frac{10}{3}\right)e^{-t/3} = -0.3333e^{-t/3}\,\text{A}
$$

El signo negativo indica que la corriente sale del capacitor por su terminal superior.

*Verificación.*
LTK para $t > 0$: la corriente $i$ recorre el de 20 Ω de $a$ hacia el capacitor y vuelve por el de 10 Ω de abajo hacia arriba, así que $v_a = -10i$ y $v = v_a - 20i = -30i$; con los valores, $-30 \cdot (-0.3333e^{-t/3}) = 10e^{-t/3}$.
Balance de energía: el capacitor guarda $\tfrac{1}{2} \cdot 0.1 \cdot 10^2 = 5\,\text{J}$, y los resistores disipan $\int_0^\infty 30 \cdot \tfrac{1}{9}e^{-2t/3}\,dt = 30 \cdot \tfrac{1}{9} \cdot \tfrac{3}{2} = 5\,\text{J}$.
