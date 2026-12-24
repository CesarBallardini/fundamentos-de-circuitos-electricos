*Planteo.*
En la figura 10.117, la fuente $\mathbf{V}_s$ ($+$ arriba) llega a la entrada inversora del amplificador operacional por el resistor $R_1$ y el capacitor $C_1$ en serie; la realimentación, entre esa entrada y la salida, es el resistor $R_2$ en serie con el capacitor $C_2$, y la entrada no inversora está en la referencia.
Se pide $\mathbf{A}_v = \mathbf{V}_o/\mathbf{V}_s$ en general y en $\omega = 0$, $\omega \to \infty$, $\omega = 1/R_1C_1$ y $\omega = 1/R_2C_2$.

*Ecuaciones.*
Es un inversor con impedancias de entrada y de realimentación:

$$
\mathbf{A}_v = -\frac{\mathbf{Z}_f}{\mathbf{Z}_i} = -\frac{R_2 + 1/(j\omega C_2)}{R_1 + 1/(j\omega C_1)}
$$

Multiplicando numerador y denominador por $j\omega C_1C_2$:

$$
\mathbf{A}_v = -\frac{C_1}{C_2} \cdot \frac{1 + j\omega R_2C_2}{1 + j\omega R_1C_1}
$$

*Solución.*
- $\omega = 0$: los dos paréntesis valen 1 y $\mathbf{A}_v = -C_1/C_2$; los capacitores dominan las dos ramas.
- $\omega \to \infty$: el cociente tiende a $\omega R_2C_2/(\omega R_1C_1)$ y $\mathbf{A}_v \to -(C_1/C_2)(R_2C_2/R_1C_1) = -R_2/R_1$; los capacitores son cortocircuitos.
- $\omega = 1/R_1C_1$: el denominador vale $1 + j$ y

$$
\mathbf{A}_v = -\frac{C_1}{C_2} \cdot \frac{1 + jR_2C_2/R_1C_1}{1 + j}
$$

- $\omega = 1/R_2C_2$: el numerador vale $1 + j$ y

$$
\mathbf{A}_v = -\frac{C_1}{C_2} \cdot \frac{1 + j}{1 + jR_1C_1/R_2C_2}
$$

*Verificación.*
Con valores de prueba (datos supuestos) $R_1 = 1\,\text{k}\Omega$, $C_1 = 1\,\mu\text{F}$, $R_2 = 4\,\text{k}\Omega$, $C_2 = 0.5\,\mu\text{F}$: en $\omega = 1/R_1C_1 = 1000\,\text{rad/s}$ el cociente directo $-(4000 - j2000)/(1000 - j1000)$ da $-3 - j1$, y la fórmula, $-2(1 + j2)/(1 + j)$, también.
En $\omega = 1/R_2C_2 = 500\,\text{rad/s}$, $-(4000 - j4000)/(1000 - j2000) = -2.4 - j0.8$, igual a $-2(1 + j)/(1 + j0.5)$.
Los casos extremos coinciden con los límites físicos: a frecuencia nula la ganancia es la del divisor capacitivo y a frecuencia infinita la del inversor resistivo.
