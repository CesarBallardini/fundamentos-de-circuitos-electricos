*Planteo.*
La figura 10.70 tiene dos cuadripolos con entrada $\mathbf{V}_i$ y salida $\mathbf{V}_o$ (en vacío).
En a), $R$ y $L$ van en serie desde la entrada y $C$ en derivación, con $\mathbf{V}_o$ sobre $C$; en b), $R$ y $C$ van en serie y $L$ en derivación, con $\mathbf{V}_o$ sobre $L$.
Se pide $\mathbf{V}_o/\mathbf{V}_i$ en cada uno para $\omega = 0$, $\omega \to \infty$ y $\omega^2 = 1/LC$.

*Ecuaciones.*
Sin carga en la salida, los tres elementos de cada circuito llevan la misma corriente y la salida es un divisor de tensión sobre la impedancia serie total $R + j\omega L + 1/(j\omega C)$.
Al multiplicar numerador y denominador por $j\omega C$:

$$
\text{a)}\quad \frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{1/(j\omega C)}{R + j\omega L + 1/(j\omega C)} = \frac{1}{1 - \omega^2 LC + j\omega RC}
$$

$$
\text{b)}\quad \frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{j\omega L}{R + j\omega L + 1/(j\omega C)} = \frac{-\omega^2 LC}{1 - \omega^2 LC + j\omega RC}
$$

*Solución.*
a) Con $\omega = 0$ el cociente vale 1 (el capacitor es un circuito abierto y no cae tensión en $R$ ni en $L$); con $\omega \to \infty$ tiende a 0 (el capacitor es un corto).
En $\omega^2 = 1/LC$ el término $1 - \omega^2 LC$ se anula y, con $\omega RC = RC/\sqrt{LC} = R\sqrt{C/L}$,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{1}{j\omega RC} = -\frac{j}{R}\sqrt{\frac{L}{C}}
$$

b) Con $\omega = 0$ el cociente vale 0 (el capacitor en serie bloquea y el inductor es un corto); con $\omega \to \infty$ tiende a 1.
En $\omega^2 = 1/LC$:

$$
\frac{\mathbf{V}_o}{\mathbf{V}_i} = \frac{-1}{j\omega RC} = \frac{j}{R}\sqrt{\frac{L}{C}}
$$

El circuito a) es un pasabajos y el b) un pasaaltos; en la resonancia $j\omega L + 1/(j\omega C) = 0$, sólo queda $R$ en el denominador y la salida, de módulo $\sqrt{L/C}/R$, está en cuadratura con la entrada.

*Verificación.*
Con datos supuestos $R = 2\,\Omega$, $L = 1\,\text{H}$ y $C = 0.25\,\text{F}$ ($\omega_0 = 2\,\text{rad/s}$, $\sqrt{L/C}/R = 1$), el divisor calculado con las impedancias numéricas da en $\omega = 2$ los valores $-j1$ en a) y $j1$ en b), y en $\omega = 1$ da $0.923077 - j0.615385$ y $-0.230769 + j0.153846$, iguales a los de las fórmulas.
En $\omega = 10^{-6}$ y $\omega = 10^6\,\text{rad/s}$ los cocientes numéricos se apartan de 1 y de 0 en menos de $10^{-5}$.
