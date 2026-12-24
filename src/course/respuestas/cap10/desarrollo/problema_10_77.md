*Planteo.*
En la figura 10.120, la fuente $v_s$ ($+$ arriba) llega por el resistor $R_1$ a la entrada no inversora, de la que baja el capacitor $C_1$ a la referencia.
La entrada inversora tiene el resistor $R_3$ a la referencia y, hasta la salida, el resistor $R_2$ en paralelo con el capacitor $C_2$.
Se pide la ganancia de lazo cerrado $\mathbf{V}_o/\mathbf{V}_s$.

*Ecuaciones.*
La entrada no inversora no toma corriente, así que $R_1$ y $C_1$ forman un divisor sin carga:

$$
\mathbf{V}_P = \mathbf{V}_s\,\frac{1/(j\omega C_1)}{R_1 + 1/(j\omega C_1)} = \frac{\mathbf{V}_s}{1 + j\omega R_1C_1}
$$

El resto es un no inversor con $\mathbf{Z}_f = R_2 \parallel 1/(j\omega C_2) = R_2/(1 + j\omega R_2C_2)$:

$$
\mathbf{V}_o = \mathbf{V}_P\left(1 + \frac{\mathbf{Z}_f}{R_3}\right)
$$

*Solución.*
$1 + \mathbf{Z}_f/R_3 = (R_3(1 + j\omega R_2C_2) + R_2)/(R_3(1 + j\omega R_2C_2))$, y el producto con el divisor da

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{R_2 + R_3 + j\omega R_2R_3C_2}{R_3(1 + j\omega R_1C_1)(1 + j\omega R_2C_2)}
$$

*Verificación.*
En $\omega = 0$ los capacitores están abiertos y la ganancia queda $(R_2 + R_3)/R_3 = 1 + R_2/R_3$, la del no inversor resistivo; para $\omega \to \infty$ tiende a 0 porque $C_1$ pone en corto la entrada.
Con valores de prueba (datos supuestos) $R_1 = R_3 = 1\,\text{k}\Omega$, $C_1 = 1\,\mu\text{F}$, $R_2 = 2\,\text{k}\Omega$, $C_2 = 0.5\,\mu\text{F}$ y $\omega = 1000\,\text{rad/s}$: $\mathbf{V}_P = 1/(1 + j1) = 0.5 - j0.5$, $\mathbf{Z}_f = 1000 - j1000\,\Omega$ y $\mathbf{V}_P(1 + \mathbf{Z}_f/1000) = 0.5 - j1.5$; la fórmula da $(3000 + j1000)/(1000(1 + j)(1 + j)) = 0.5 - j1.5$.
