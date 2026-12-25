*Planteo.*
Los elementos del problema 14.25, $R = 2\,\text{k}\Omega$, $L = 40\,\text{mH}$ y $C = 1\,\mu\text{F}$, se conectan en paralelo (esquema propio).
Se pide la impedancia $\mathbf{Z}$ vista desde los bornes en la resonancia $\omega_0$ y en $\omega_0/4$, $\omega_0/2$, $2\omega_0$ y $4\omega_0$.

*Ecuaciones.*
En paralelo se suman las admitancias:

$$
\mathbf{Y}(\omega) = \frac{1}{R} + j\left(\omega C - \frac{1}{\omega L}\right),
\qquad
\mathbf{Z} = \frac{1}{\mathbf{Y}},
\qquad
\omega_0 = \frac{1}{\sqrt{LC}} = 5000\,\text{rad/s}
$$

*Solución.*
En $\omega_0$ las dos susceptancias valen $\omega_0 C = 1/(\omega_0 L) = 5\,\text{mS}$, y en $k\omega_0$ la susceptancia total es $0.005\,(k - 1/k)\,\text{S}$; la conductancia es $1/R = 0.5\,\text{mS}$:

| $\omega$ | $\mathbf{Y}$ (S) | $\mathbf{Z}$ (Ω) |
|:--|:--|:--|
| $\omega_0/4 = 1250$ rad/s | $0.0005 - j0.01875$ | $1.42121 + j53.2954 = 53.3144\angle 88.4725^\circ$ |
| $\omega_0/2 = 2500$ rad/s | $0.0005 - j0.0075$ | $8.84956 + j132.743 = 133.038\angle 86.1859^\circ$ |
| $\omega_0 = 5000$ rad/s | $0.0005$ | $2000$ |
| $2\omega_0 = 10000$ rad/s | $0.0005 + j0.0075$ | $8.84956 - j132.743 = 133.038\angle -86.1859^\circ$ |
| $4\omega_0 = 20000$ rad/s | $0.0005 + j0.01875$ | $1.42121 - j53.2954 = 53.3144\angle -88.4725^\circ$ |

*Verificación.*
En $\omega_0/2$, a mano: $\mathbf{Z} = (0.0005 + j0.0075)/(0.0005^2 + 0.0075^2) = (0.0005 + j0.0075)/5.65 \times 10^{-5} = 8.84956 + j132.743\,\Omega$.
Casos límite: con $\omega \to 0$ la bobina cortocircuita los bornes y con $\omega \to \infty$ lo hace el capacitor, $\mathbf{Z} \to 0$; por eso, al revés que en el RLC en serie del 14.25, la resonancia es el máximo de $|\mathbf{Z}|$, y la parte imaginaria es inductiva debajo de $\omega_0$ y capacitiva encima.
El apéndice G imprime $1/\sqrt{LC - R^2C^2}$: es la respuesta del problema 14.38, correcta para ese problema.
La netlist de la caja simula el paralelo y halla la misma $\omega_0$.
