*Planteo.*
En la figura 11.78, la fuente $240\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 50 Ω, el nodo superior $b$, del que bajan el capacitor de $-j20\,\Omega$ y la fuente de corriente $4\angle 0^\circ\,\text{A}$, que inyecta su corriente en $b$ (flecha hacia arriba); de $b$ sale también la serie del inductor de $j30\,\Omega$ y el resistor de 40 Ω, que baja a la referencia.
Se pide la potencia reactiva del inductor y del capacitor.
El enunciado no dice si los fasores son de pico o eficaces: se toman eficaces, como hace el libro desde la sección 11.4; con fasores de pico las potencias son la mitad.

*Ecuaciones.*
La LCK en $b$, con $1/(-j20) = j0.05$ y $1/(40 + j30) = 0.016 - j0.012$:

$$
\frac{\mathbf{V}_b - 240}{50} + j0.05\,\mathbf{V}_b + (0.016 - j0.012)\,\mathbf{V}_b = 4
\quad\Rightarrow\quad
\mathbf{V}_b(0.036 + j0.038) = 8.8
$$

Las potencias reactivas son $Q_L = I_L^2 X_L$ y $Q_C = -V_b^2/|X_C|$, con $\mathbf{I}_L = \mathbf{V}_b/(40 + j30)$.

*Solución.*

$$
\mathbf{V}_b = \frac{8.8}{0.052345\angle 46.5482^\circ} = 168.115\angle -46.5482^\circ\,\text{V}
$$

$$
I_L = \frac{168.115}{50} = 3.36231\,\text{A},
\qquad
Q_L = 3.36231^2 \cdot 30 = 339.153\,\text{VAR},
\qquad
Q_C = -\frac{168.115^2}{20} = -1413.14\,\text{VAR}
$$

Con fasores de pico: $Q_L = 169.577\,\text{VAR}$ y $Q_C = -706.569\,\text{VAR}$.

*Verificación.*
Conservación de la potencia compleja.
Por el 50 Ω pasan $\mathbf{I}_{50} = (240 - \mathbf{V}_b)/50 = 3.48511\angle 44.4569^\circ\,\text{A}$; la fuente de tensión entrega $240\,\mathbf{I}_{50}^* = 597.022 - j585.81\,\text{VA}$ y la de corriente, $4\mathbf{V}_b = 462.482 - j488.175\,\text{VA}$: juntas, $1059.5 - j1073.99\,\text{VA}$.
Los resistores absorben $607.299 + 452.204 = 1059.5\,\text{W}$ (50 Ω y 40 Ω), y los elementos reactivos $339.153 - 1413.14 = -1073.99\,\text{VAR}$: el balance cierra.
La netlist de la caja simula el circuito y da las mismas potencias reactivas.
El apéndice G imprime 169.65 VAR y −707.3 VAR, la lectura con fasores de pico.
