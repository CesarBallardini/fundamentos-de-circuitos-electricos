*Planteo.*
En la figura 13.77, la fuente $2\cos 4t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 4 Ω, la bobina de 2 H, que baja a la línea común; está acoplada (1 H) con la bobina de 1 H, también entre la línea superior del secundario y la común, en paralelo con el resistor de 2 Ω, sobre el que está $v(t)$ ($+$ arriba).
Los dos puntos están arriba.
Se pide $v(t)$.

*Ecuaciones.*
A $\omega = 4\,\text{rad/s}$: $j\omega L_1 = j8\,\Omega$, $j\omega L_2 = j4\,\Omega$ y $j\omega M = j4\,\Omega$; la fuente es $2\angle 0^\circ\,\text{V}$ (fasor de pico).
Con las mallas horarias, $\mathbf{I}_1$ baja por la bobina de 2 H y entra por su punto; $\mathbf{I}_2$ sube por la de 1 H y sale por el suyo.
Una entra y la otra sale: la mutua lleva $-j4\,\Omega$.

$$
(4 + j8)\,\mathbf{I}_1 - j4\,\mathbf{I}_2 = 2,
\qquad
-j4\,\mathbf{I}_1 + (2 + j4)\,\mathbf{I}_2 = 0
$$

$\mathbf{I}_2$ baja por el resistor de 2 Ω, así que $\mathbf{V} = 2\,\mathbf{I}_2$.

*Solución.*
La segunda ecuación da $\mathbf{I}_2 = j4\,\mathbf{I}_1/(2 + j4)$; con ella, la impedancia de entrada es $4 + j8 + 16/(2 + j4) = 5.6 + j4.8\,\Omega$:

$$
\mathbf{I}_1 = \frac{2}{5.6 + j4.8} = 0.205882 - j0.176471\,\text{A},
\qquad
\mathbf{I}_2 = 0.235294 - j0.0588235\,\text{A}
$$

$$
\mathbf{V} = 2\,\mathbf{I}_2 = 0.470588 - j0.117647 = 0.485071\angle -14.0362^\circ\,\text{V},
\qquad
v(t) = 0.4851\cos(4t - 14.04^\circ)\,\text{V}
$$

*Verificación.*
Con el equivalente T (bornes inferiores comunes y los dos puntos arriba): $L_1 - M = 1\,\text{H}$ ($j4\,\Omega$) en el primario, $L_2 - M = 0$ en el secundario y $M = 1\,\text{H}$ ($j4\,\Omega$) en la rama común.
El nodo central queda unido al resistor de 2 Ω, y el nodal es

$$
\mathbf{V} = \frac{2/(4 + j4)}{1/(4 + j4) + 1/(j4) + 1/2} = 0.470588 - j0.117647\,\text{V},
$$

el mismo fasor.
Balance de potencia: la fuente entrega $\tfrac{1}{2} \cdot 2\,\mathbf{I}_1^* = 0.205882 + j0.176471\,\text{VA}$, y los resistores disipan $\tfrac{1}{2} \cdot 4 \cdot 0.271163^2 + \tfrac{1}{2} \cdot 2 \cdot 0.242536^2 = 0.147059 + 0.0588235 = 0.205882\,\text{W}$.
La netlist de la caja simula el circuito y da el mismo fasor.
