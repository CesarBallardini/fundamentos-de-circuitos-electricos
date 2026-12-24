*Planteo.*
En la figura 8.71, la fuente de 15 A (flecha hacia arriba) y el resistor de 4 Ω están en paralelo entre el nodo superior izquierdo y la línea inferior, y ese nodo es el contacto $A$ de la llave; el contacto $B$ lleva al resistor de 10 Ω, que baja a la línea inferior; el polo común lleva al inductor de 0.25 H y al capacitor de 0.04 F (tensión $v$, $+$ arriba), que baja a la línea inferior.
En $t = 0$ la llave pasa de $A$ a $B$.
Se pide $v(t)$ para todo $t \geq 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor no deja pasar corriente, así que tampoco la lleva el inductor; los 15 A recorren el de 4 Ω, y el capacitor toma su tensión:

$$
v(0^-) = 15 \cdot 4 = 60\,\text{V},
\qquad
i_L(0^-) = 0
$$

Para $t > 0$ el capacitor, el inductor y el de 10 Ω forman un lazo serie sin fuente:

$$
\alpha = \frac{10}{2 \cdot 0.25} = 20\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{0.25 \cdot 0.04}} = 10\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 60\,\text{V}$ y $dv/dt(0^+) = i_L(0^+)/C = 0$; valor final $v(\infty) = 0$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-20 \pm \sqrt{400 - 100} = -20 \pm 17.320508$, es decir, $s_1 = -2.679492$ y $s_2 = -37.320508\,\text{s}^{-1}$:

$$
A + B = 60,
\qquad
s_1 A + s_2 B = 0
\quad\Rightarrow\quad
A = \frac{60\,s_2}{s_2 - s_1} = 64.641016,
\quad
B = -4.641016
$$

$$
v(t) = 60\,\text{V}\ (t < 0),
\qquad
v(t) = 64.64e^{-2.679t} - 4.641e^{-37.32t}\,\text{V}\ (t \geq 0)
$$

*Verificación.*
Balance de energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot 0.04 \cdot 60^2 = 72\,\text{J}$, y la integración numérica de $10i^2$, con $i = 0.04\,dv/dt$, da 72.000 J disipados en el de 10 Ω.
La simulación de la netlist de la caja da $v = 60\,\text{V}$ antes de la maniobra, $v(0^+) = 60\,\text{V}$ y $v(\infty) = 0$.
