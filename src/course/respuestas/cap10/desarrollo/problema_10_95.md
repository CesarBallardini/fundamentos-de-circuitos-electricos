*Planteo.*
En la figura 10.136, el amplificador es un inversor de ganancia $-R_f/R_i$, con $R_i$ que llega a la entrada inversora desde el nodo $X$ y $R_f$ hasta la salida $\mathbf{V}_o$.
La red de realimentación sale de $\mathbf{V}_o$: el inductor $L_1$ baja a la referencia, el capacitor $C$ va hasta $X$ y el inductor $L_2$ baja de $X$ a la referencia; no se indica acoplamiento entre los inductores.
Se pide demostrar que la frecuencia de oscilación es $f_o = 1/(2\pi\sqrt{C(L_1 + L_2)})$.

*Ecuaciones.*
Igual que en el oscilador de Colpitts del problema 10.93, la red se vuelve resistiva cuando se anula la impedancia del lazo $L_1$, $C$, $L_2$:

$$
j\omega L_1 + \frac{1}{j\omega C} + j\omega L_2 = 0
$$

Con $R_i$ grande frente a la reactancia de $L_2$, $C$ y $L_2$ forman un divisor:

$$
\frac{\mathbf{V}_X}{\mathbf{V}_o} = \frac{j\omega L_2}{1/(j\omega C) + j\omega L_2}
$$

*Solución.*
De la condición, $\omega(L_1 + L_2) = 1/(\omega C)$:

$$
\omega_o^2 = \frac{1}{C(L_1 + L_2)}
\quad\Rightarrow\quad
f_o = \frac{1}{2\pi\sqrt{C(L_1 + L_2)}}
$$

En $\omega_o$, $1/(j\omega C) + j\omega L_2 = -j\omega L_1$, y

$$
\frac{\mathbf{V}_X}{\mathbf{V}_o} = \frac{j\omega L_2}{-j\omega L_1} = -\frac{L_2}{L_1}
$$

El inversor compensa la inversión de fase, y la ganancia de lazo $(R_f/R_i)(L_2/L_1) \ge 1$ exige $R_f/R_i \ge L_1/L_2$.

*Verificación.*
Unidades: $C(L_1 + L_2)$ tiene las de $\text{s}^2$.
Con valores de prueba (datos supuestos) $L_1 = L_2 = 1\,\text{mH}$, $C = 10\,\text{nF}$ y 1 kΩ de resistencia de salida del amplificador, la transferencia de la red es real en $35.5881\,\text{kHz}$, la frecuencia que da la fórmula, y allí vale $-1 = -L_2/L_1$.
