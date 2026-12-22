*Planteo.*
En la figura 7.107 *a*), el polo común de la llave une el resistor de 2 Ω, que lleva al capacitor de 3 F (con $v$, $+$ arriba), con uno de dos contactos: el de la rama de 12 V y 3 Ω, o el de la fuente de 4 V.
Según la flecha, la llave pasa del contacto de 12 V al de 4 V en $t = 0$.
En la figura 7.107 *b*), la fuente de 6 A (flecha hacia arriba) y el resistor de 2 Ω están en paralelo entre el nodo superior izquierdo $a$ y la línea inferior; de $a$ sale el resistor de 4 Ω hacia el capacitor de 5 F (con $v$, $+$ arriba), y la llave, que se cierra en $t = 0$, está en paralelo con el de 4 Ω.
El cruce del cable del 2 Ω con el del 4 Ω se lee como unión, sin puente.
Se pide la tensión del capacitor para $t < 0$ y $t > 0$ en cada circuito.

*Ecuaciones.*
En cd el capacitor es un circuito abierto, y para $t > 0$, $v(t) = v(\infty) + [v(0) - v(\infty)]\,e^{-t/\tau}$ con $\tau = R_{Th}C$.

a) Antes, sin corriente, no cae tensión en los resistores y $v(0) = 12\,\text{V}$.
Después, el capacitor ve la fuente de 4 V a través del de 2 Ω:

$$
v(\infty) = 4\,\text{V},
\qquad
\tau = 2 \cdot 3
$$

b) Antes, por el de 4 Ω no circula corriente en cd, así que los 6 A bajan todos por el de 2 Ω y $v = v_a = 6 \cdot 2$.
Después, la llave une $a$ con el capacitor, y en cd sigue valiendo $v = 6 \cdot 2$.

*Solución.*
a)

$$
v = 12\,\text{V}\ (t < 0),
\qquad
\tau = 6\,\text{s},
\qquad
v(t) = 4 + 8e^{-t/6}\,\text{V}\ (t > 0)
$$

b) $v = 12\,\text{V}$ antes y después: el valor inicial y el final coinciden, así que no hay transitorio y $v(t) = 12\,\text{V}$ para todo $t$.

*Verificación.*
a) LTK por la malla de 4 V para $t > 0$: la corriente hacia el capacitor es $i = C\,dv/dt = 3 \cdot (-\tfrac{8}{6})e^{-t/6} = -4e^{-t/6}\,\text{A}$, y $v + 2i = 4 + 8e^{-t/6} - 8e^{-t/6} = 4\,\text{V}$.
b) Con $v = 12\,\text{V}$ constante, la corriente del capacitor es nula, la del 4 Ω (o la de la llave) también, y la LCK en $a$ da $6 = 12/2$: la solución constante cumple todas las ecuaciones después de la maniobra.
