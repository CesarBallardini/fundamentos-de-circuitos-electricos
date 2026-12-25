*Planteo.*
En la figura 13.93, la fuente $12\cos 4t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 2 Ω, la bobina de 4 H (punto arriba).
Está acoplada ($M = 1\,\text{H}$) con la bobina de 2 H (punto abajo), en paralelo con el capacitor de ¼ F y el resistor de 1 Ω, sobre el que está $v_o$ ($+$ arriba).
Se piden el coeficiente de acoplamiento, $v_o$ y la energía de las bobinas en $t = 2\,\text{s}$.

*Ecuaciones.*
$k = M/\sqrt{L_1 L_2} = 1/\sqrt{8}$.
A $\omega = 4\,\text{rad/s}$: $j16\,\Omega$, $j8\,\Omega$, $j\omega M = j4\,\Omega$ y $1/(j\omega C) = -j1\,\Omega$; la fuente es $12\angle 0^\circ\,\text{V}$ (pico).
El capacitor y el resistor en paralelo forman $\mathbf{Z}_L = 1/(1 + j1) = 0.5 - j0.5\,\Omega$.
$\mathbf{I}_1$ baja por la bobina de 4 H y entra por su punto; $\mathbf{I}_2$ sube por la de 2 H, entra por su punto (abajo) y sale hacia la carga, así que $\mathbf{V}_o = \mathbf{Z}_L\mathbf{I}_2$.
Las dos entran por los puntos y la mutua suma:

$$
12 = (2 + j16)\,\mathbf{I}_1 + j4\,\mathbf{I}_2,
\qquad
0 = j4\,\mathbf{I}_1 + (j8 + \mathbf{Z}_L)\,\mathbf{I}_2
$$

*Solución.*

$$
k = \frac{1}{\sqrt{8}} = 0.353553
$$

La segunda ecuación da $\mathbf{I}_2 = -j4\,\mathbf{I}_1/(0.5 + j7.5)$, y la primera, con la reflejada $16/(0.5 + j7.5) = 0.141593 - j2.12389\,\Omega$:

$$
\mathbf{I}_1 = \frac{12}{2.14159 + j13.8761} = 0.130365 - j0.844676\,\text{A},
\qquad
\mathbf{I}_2 = -0.0991201 + j0.443886\,\text{A}
$$

$$
\mathbf{V}_o = (0.5 - j0.5)\,\mathbf{I}_2 = 0.172383 + j0.271503 = 0.321605\angle 57.5877^\circ\,\text{V},
\qquad
v_o(t) = 0.3216\cos(4t + 57.59^\circ)\,\text{V}
$$

En $t = 2\,\text{s}$, $4t = 8\,\text{rad}$ ($98.3662^\circ$ después de quitar vueltas enteras): $i_1 = 0.854677\cos(98.3662^\circ - 81.2264^\circ) = 0.816719\,\text{A}$ e $i_2 = 0.454818\cos(98.3662^\circ + 102.588^\circ) = -0.42474\,\text{A}$, las dos medidas entrando por los puntos:

$$
w = \tfrac{1}{2}(4)\,i_1^2 + \tfrac{1}{2}(2)\,i_2^2 + (1)\,i_1 i_2 = 1.33406 + 0.180404 - 0.346893 = 1.16757\,\text{J}
$$

*Verificación.*
Balance de potencia (pico): la fuente entrega $\tfrac{1}{2} \cdot 12\,\mathbf{I}_1^* = 0.782187 + j5.06806\,\text{VA}$, y los resistores disipan $\tfrac{1}{2} \cdot 2 \cdot 0.854677^2 + \tfrac{1}{2} \cdot 0.321605^2/1 = 0.730473 + 0.0517149 = 0.782187\,\text{W}$.
Caso límite: con $M \to 0$ el secundario no recibe nada y $v_o \to 0$; con $k = 0.354$ el acoplamiento es débil y $|\mathbf{V}_o|$ es apenas el 2.7 % de la fuente.
La netlist de la caja simula el circuito y da el mismo $\mathbf{V}_o$.
