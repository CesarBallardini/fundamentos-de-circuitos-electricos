*Planteo.*
En la figura 8.90, la fuente de 4 A (flecha hacia arriba) y el resistor de 1 Ω están entre el nodo superior izquierdo $a$ y la línea inferior; de $a$ sale el resistor de 6 Ω hacia el nodo $b$, y por encima la fuente de 2 A, con la flecha de $b$ hacia $a$; la llave une $a$ con la línea inferior; de $b$ salen el inductor de 1 H y el capacitor de 1/25 F (tensión $v$, $+$ arriba) hasta la línea inferior.
El cable vertical de la fuente de 2 A cruza en recto el cable de $a$: es una unión, así que la fuente va de $b$ a $a$; con la otra lectura la fuente de 2 A quedaría en serie con la llave abierta antes de $t = 0$, lo que no es posible.
La flecha gira hacia el contacto: la llave se cierra en $t = 0$; se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, con la llave abierta y en cd, el capacitor no conduce y la rama del inductor no lleva corriente: los 2 A que la fuente saca de $b$ llegan por el de 6 Ω, y la LCK en $a$ da

$$
4 + 2 = \frac{v_a}{1} + 2
\quad\Rightarrow\quad
v_a = 4\,\text{V},
\qquad
v_b = v_a - 6 \cdot 2 = -8\,\text{V}
$$

Con el inductor como un corto, $v(0^-) = v_b = -8\,\text{V}$ e $i_L(0^-) = 0$.
Para $t > 0$ la llave pone $a$ en la referencia (y anula el de 1 Ω y la fuente de 4 A); la red vista desde $b$ equivale a $V_{Th} = 0 - 6 \cdot 2 = -12\,\text{V}$ con $R_{Th} = 6\,\Omega$, y queda un *RLC* en serie:

$$
\alpha = \frac{6}{2 \cdot 1} = 3\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1/25}} = 5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = -8\,\text{V}$ y $dv/dt(0^+) = i_L(0^+)/C = 0$; valor final $v(\infty) = V_{Th} = -12\,\text{V}$.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{25 - 9} = 4\,\text{rad/s}$: $A = -8 - (-12) = 4$ y $B = (0 + 3 \cdot 4)/4 = 3$:

$$
v(t) = -12 + e^{-3t}\left(4\cos 4t + 3\sin 4t\right)\,\text{V}, \quad t > 0
$$

*Verificación.*
La LTK del lazo es $LC\,d^2v/dt^2 + R_{Th}C\,dv/dt + v = -12$; en $t = 0.3\,\text{s}$ la expresión da $v = -10.273889$, $dv/dt = -9.473470$ y $d^2v/dt^2 = 13.688044$, y $0.04 \cdot 13.688044 + 0.24 \cdot (-9.473470) - 10.273889 = -12.000$.
La simulación de la netlist de la caja da $v(0^+) = -8\,\text{V}$, $v(\infty) = -12\,\text{V}$ y $\omega_d = 4.00007\,\text{rad/s}$.
