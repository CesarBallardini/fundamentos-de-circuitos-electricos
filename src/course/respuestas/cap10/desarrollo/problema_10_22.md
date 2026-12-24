*Planteo.*
En la figura 10.71, la fuente $\mathbf{V}_s$ alimenta, a través de $R_1$, un nodo del que bajan la rama de $R_2$ en serie con $L$ y el capacitor $C$, sobre el que se mide $\mathbf{V}_o$ ($+$ arriba).
Se pide $\mathbf{V}_o/\mathbf{V}_s$.

*Ecuaciones.*
La impedancia del paralelo es

$$
\mathbf{Z} = (R_2 + j\omega L) \parallel \frac{1}{j\omega C} = \frac{R_2 + j\omega L}{1 + j\omega C(R_2 + j\omega L)} = \frac{R_2 + j\omega L}{1 - \omega^2 LC + j\omega R_2 C}
$$

y el divisor de tensión da $\mathbf{V}_o/\mathbf{V}_s = \mathbf{Z}/(R_1 + \mathbf{Z})$.

*Solución.*
Al multiplicar numerador y denominador por $1 - \omega^2 LC + j\omega R_2 C$:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_s} = \frac{R_2 + j\omega L}{R_1(1 - \omega^2 LC + j\omega R_2 C) + R_2 + j\omega L} = \frac{R_2 + j\omega L}{R_1 + R_2 - \omega^2 LCR_1 + j\omega(L + R_1 R_2 C)}
$$

*Verificación.*
Casos límite: con $\omega = 0$ el capacitor es un circuito abierto y el inductor un corto, y el cociente vale $R_2/(R_1 + R_2)$, el divisor resistivo; con $\omega \to \infty$ el capacitor es un corto y el cociente tiende a $j\omega L/(-\omega^2 LCR_1) \to 0$.
Con datos supuestos $R_1 = 1\,\Omega$, $R_2 = 2\,\Omega$, $L = 1\,\text{H}$, $C = 0.5\,\text{F}$ y $\omega = 1\,\text{rad/s}$: $\mathbf{Z} = (2 + j1) \parallel (-j2) = 1.6 - j1.2\,\Omega$ y $\mathbf{Z}/(1 + \mathbf{Z}) = 0.682927 - j0.146341$; la fórmula da $(2 + j1)/(2.5 + j2) = 0.682927 - j0.146341$.
