*Planteo.*
En la figura 8.124, la fuente $v_s$, el resistor $R$ y el inductor $L$ (corriente $i$, hacia la derecha) llegan al nodo superior, del que bajan el capacitor $C$ (tensión $v$, $+$ arriba) y el diodo túnel (corriente $i_D$, hacia abajo, y tensión $v_D = v$).
El diodo es un resistor no lineal, $i_D = f(v_D)$; se pide la ecuación diferencial del circuito en términos de $v$ e $i_D$.

*Ecuaciones.*
La LTK en el lazo de la fuente y la LCK en el nodo superior son

$$
L\,\frac{di}{dt} + Ri + v = v_s,
\qquad
i = C\,\frac{dv}{dt} + i_D
$$

*Solución.*
Derivando la LCK, $di/dt = C\,d^2v/dt^2 + di_D/dt$; reemplazando $i$ y $di/dt$ en la LTK:

$$
LC\,\frac{d^2v}{dt^2} + RC\,\frac{dv}{dt} + L\,\frac{di_D}{dt} + Ri_D + v = v_s
$$

Con $i_D = f(v)$, $di_D/dt = f'(v)\,dv/dt$, y la ecuación queda sólo en $v$:

$$
LC\,\frac{d^2v}{dt^2} + \left(RC + Lf'(v)\right)\frac{dv}{dt} + Rf(v) + v = v_s
$$

Es una ecuación no lineal de segundo orden; en la zona de resistencia negativa del diodo, $f'(v) < 0$, el coeficiente de $dv/dt$ puede volverse negativo, y con amortiguamiento negativo el circuito oscila.

*Verificación.*
Caso límite: si el diodo fuera un resistor lineal $R_D$, $f(v) = v/R_D$ y $f'(v) = 1/R_D$, y la ecuación sería $LC\,v'' + (RC + L/R_D)\,v' + (1 + R/R_D)\,v = v_s$, la de una rama *RL* en serie que alimenta un *RC* en paralelo, con $v(\infty) = v_s R_D/(R + R_D)$, el divisor de tensión de cd.
Unidades: cada término es una tensión, porque $LC$ se mide en $\text{s}^2$, $RC$ y $L/R_D$ en s, y $Rf(v)$ en $\Omega \cdot \text{A}$.
El apéndice G del libro imprime la ecuación sin el término en $v$; dividida por $LC$, la ecuación completa es $d^2v/dt^2 + (R/L)\,dv/dt + v/(LC) + (R/(LC))\,i_D + (1/C)\,di_D/dt = v_s/(LC)$.
