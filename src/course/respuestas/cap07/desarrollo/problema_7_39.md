*Planteo.*
En la figura 7.106 *a*), la fuente de 20 V alimenta por el resistor de 4 Ω el nodo superior, del que bajan el capacitor de 2 F, con $v$ ($+$ arriba), y la rama del resistor de 1 Ω en serie con la llave, que se abre en $t = 0$ según su flecha.
En la figura 7.106 *b*), la fuente de 12 V ($+$ arriba), el capacitor de 2 F (con $v$, $+$ a la izquierda) y el resistor de 3 Ω forman un lazo que se cierra entre el nodo superior central $m$ y el nodo inferior central $q$; entre $m$ y $q$ están también el resistor de 4 Ω, la fuente de 2 A (flecha hacia $m$) y la llave, que se cierra en $t = 0$.
Se pide la tensión del capacitor para $t < 0$ y $t > 0$ en cada circuito.

*Ecuaciones.*
En cd el capacitor es un circuito abierto; para $t > 0$, $v(t) = v(\infty) + [v(0) - v(\infty)]\,e^{-t/\tau}$ con $\tau = R_{Th}C$.

a) Antes, con la llave cerrada, $v$ es la salida del divisor de 4 Ω y 1 Ω; después, sin la rama de 1 Ω, no circula corriente en cd y $v(\infty) = 20\,\text{V}$, con el capacitor viendo 4 Ω:

$$
v(0) = 20 \cdot \frac{1}{4 + 1},
\qquad
\tau = 4 \cdot 2
$$

b) Antes, el lazo del capacitor no lleva corriente, y los 2 A bajan todos por el de 4 Ω: $v_m - v_q = 4 \cdot 2 = 8\,\text{V}$.
La LTK por el lazo, sin caída en el de 3 Ω, da $v = 12 - 8$.
Después, la llave une $m$ con $q$ y deja en cortocircuito al de 4 Ω y a la fuente de 2 A; el capacitor se carga a 12 V por el de 3 Ω:

$$
v(\infty) = 12\,\text{V},
\qquad
\tau = 3 \cdot 2
$$

*Solución.*
a)

$$
v = 4\,\text{V}\ (t < 0),
\qquad
\tau = 8\,\text{s},
\qquad
v(t) = 20 - 16e^{-t/8}\,\text{V}\ (t > 0)
$$

b)

$$
v = 4\,\text{V}\ (t < 0),
\qquad
\tau = 6\,\text{s},
\qquad
v(t) = 12 - 8e^{-t/6}\,\text{V}\ (t > 0)
$$

*Verificación.*
a) LCK en el nodo superior para $t > 0$: llega $(20 - v)/4 = 4e^{-t/8}\,\text{A}$ y baja por el capacitor $C\,dv/dt = 2 \cdot 2e^{-t/8} = 4e^{-t/8}\,\text{A}$.
b) LTK en el lazo para $t > 0$: la corriente es $i = C\,dv/dt = 2 \cdot \tfrac{8}{6}e^{-t/6} = 2.6667e^{-t/6}\,\text{A}$, su caída en el de 3 Ω es $8e^{-t/6}$, y $v + 3i = 12 - 8e^{-t/6} + 8e^{-t/6} = 12\,\text{V}$, la tensión de la fuente.
