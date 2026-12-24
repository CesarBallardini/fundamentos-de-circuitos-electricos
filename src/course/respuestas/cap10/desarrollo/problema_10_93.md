*Planteo.*
En la figura 10.135, el amplificador es un inversor de ganancia $-R_f/R_i$: $R_f$ va de la entrada inversora a la salida $\mathbf{V}_o$ y $R_i$ llega a esa entrada desde el nodo $X$; la entrada no inversora está en la referencia.
La red de realimentación sale de $\mathbf{V}_o$: el capacitor $C_1$ baja a la referencia, el inductor $L$ va hasta $X$ y el capacitor $C_2$ baja de $X$ a la referencia.
Se pide demostrar que la frecuencia de oscilación es $f_o = 1/(2\pi\sqrt{LC_T})$ con $C_T = C_1C_2/(C_1 + C_2)$, suponiendo $R_i \gg X_{C_2}$.

*Ecuaciones.*
Con $R_i \gg X_{C_2}$, la resistencia $R_i$ no carga el nodo $X$, y $L$ con $C_2$ forman un divisor:

$$
\frac{\mathbf{V}_X}{\mathbf{V}_o} = \frac{1/(j\omega C_2)}{j\omega L + 1/(j\omega C_2)}
$$

La sugerencia pide anular la parte imaginaria de la impedancia de la red de realimentación, el lazo que forman $C_1$, $L$ y $C_2$ a través de la referencia:

$$
j\omega L + \frac{1}{j\omega C_1} + \frac{1}{j\omega C_2} = 0
$$

Esa condición es la que vuelve real la transferencia cuando la salida del amplificador tiene una resistencia $R_o$ no nula: con ella, $\mathbf{V}_X/\mathbf{V}_o = \mathbf{Z}_1\mathbf{Z}_2/[R_o(\mathbf{Z}_1 + j\omega L + \mathbf{Z}_2) + \mathbf{Z}_1(j\omega L + \mathbf{Z}_2)]$, con $\mathbf{Z}_k = 1/(j\omega C_k)$; el producto $\mathbf{Z}_1\mathbf{Z}_2$ y el término $\mathbf{Z}_1(j\omega L + \mathbf{Z}_2)$ son reales, y el de $R_o$ es imaginario salvo que se anule.

*Solución.*
De la condición, $\omega L = \frac{1}{\omega}\left(\frac{1}{C_1} + \frac{1}{C_2}\right) = \frac{1}{\omega}\,\frac{C_1 + C_2}{C_1C_2}$, es decir,

$$
\omega_o^2 = \frac{C_1 + C_2}{LC_1C_2} = \frac{1}{LC_T}
\quad\Rightarrow\quad
f_o = \frac{1}{2\pi\sqrt{LC_T}},
\qquad
C_T = \frac{C_1C_2}{C_1 + C_2}
$$

En $\omega_o$, $j\omega L + 1/(j\omega C_2) = -1/(j\omega C_1)$, y la transferencia queda

$$
\frac{\mathbf{V}_X}{\mathbf{V}_o} = \frac{1/(j\omega C_2)}{-1/(j\omega C_1)} = -\frac{C_1}{C_2}
$$

La red invierte la fase, el inversor la vuelve a invertir, y la ganancia de lazo $(R_f/R_i)(C_1/C_2)$ debe ser al menos 1: $R_f/R_i \ge C_2/C_1$.

*Verificación.*
Unidades: $LC_T$ tiene las de $\text{H} \cdot \text{F} = \text{s}^2$, y $f_o$ las de $\text{s}^{-1}$.
Caso límite: con $C_1 \gg C_2$, $C_T \to C_2$ y $f_o \to 1/(2\pi\sqrt{LC_2})$, la resonancia de $L$ con $C_2$ sola.
Con los valores del problema 10.94 ($C_1 = C_2 = 20\,\text{nF}$, $L = 1.01321\,\text{mH}$) la fórmula da 50 kHz, y la netlist de ese problema, que simula la red con una resistencia de salida de 1 kΩ, halla la fase de $180^\circ$ en la misma frecuencia.
