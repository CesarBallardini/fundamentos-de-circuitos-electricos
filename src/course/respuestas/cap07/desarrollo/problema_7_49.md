*Planteo.*
En la figura 7.116 *b*), la fuente $i_s$ (flecha hacia arriba) y el resistor de 4 Ω están en paralelo entre el nodo superior izquierdo y la línea inferior; de ese nodo sale el resistor de 6 Ω hacia el capacitor de 0.5 F, con $v$ ($+$ arriba).
Según la figura 7.116 *a*), $i_s$ es un pulso de 2 A entre $t = 0$ y $t = 1\,\text{s}$, es decir, $i_s = 2u(t) - 2u(t-1)\,\text{A}$.
Se pide $v(t)$ con $v(0) = 0$.

*Ecuaciones.*
Por transformación de fuente, la fuente y el de 4 Ω equivalen a una fuente de $4i_s$ en serie con 4 Ω, y el capacitor ve

$$
R_{Th} = 4 + 6 = 10\,\Omega,
\qquad
\tau = 10 \cdot 0.5 = 5\,\text{s}
$$

Durante el pulso, el valor final hacia el que tiende $v$ es $2 \cdot 4 = 8\,\text{V}$; después del pulso, la fuente vale cero y el valor final es 0.

*Solución.*
Carga desde $v(0) = 0$:

$$
v(t) = 8 - 8e^{-t/5}\,\text{V}, \quad 0 < t < 1
$$

En $t = 1\,\text{s}$, $v(1) = 8(1 - e^{-0.2}) = 1.450154\,\text{V}$, y desde ahí la descarga:

$$
v(t) = 1.45e^{-(t-1)/5}\,\text{V}, \quad t > 1
$$

*Verificación.*
Por superposición de los dos escalones del pulso, $v = 8(1 - e^{-t/5})u(t) - 8(1 - e^{-(t-1)/5})u(t-1)$.
Para $t > 1$ queda $8e^{-(t-1)/5} - 8e^{-t/5} = 8(1 - e^{-0.2})e^{-(t-1)/5}$, la misma expresión; por ejemplo, en $t = 3\,\text{s}$ las dos formas dan $0.97207\,\text{V}$.
