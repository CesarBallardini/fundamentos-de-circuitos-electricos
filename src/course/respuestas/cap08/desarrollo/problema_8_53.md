*Planteo.*
En la figura 8.99, la fuente de 120 V y el resistor de 80 Ω llegan al nodo $a$, del que baja el capacitor de 10 mF; la llave une $a$ con el nodo $b$, del que baja el inductor de 0.25 H (corriente $i$, hacia abajo).
La llave, abierta durante un día, se cierra en $t = 0$; se pide la ecuación diferencial de $i(t)$ para $t > 0$, y con ella la respuesta.

*Ecuaciones.*
Para $t > 0$ la tensión de $a$ es la del inductor, $v = L\,di/dt$, y la LCK en $a$ es

$$
\frac{120 - v}{80} = C\,\frac{dv}{dt} + i
\quad\Rightarrow\quad
\frac{120}{80} - \frac{L}{80}\,\frac{di}{dt} = LC\,\frac{d^2i}{dt^2} + i
$$

Dividida por $LC = 0.25 \cdot 0.01 = 2.5 \times 10^{-3}\,\text{s}^2$, con $L/(80LC) = 1/(80 \cdot 0.01) = 1.25\,\text{s}^{-1}$:

$$
\frac{d^2i}{dt^2} + 1.25\,\frac{di}{dt} + 400i = 600
$$

*Solución.*
Valores iniciales: con la llave abierta, el capacitor se cargó a 120 V y el inductor no lleva corriente, así que $i(0^+) = 0$ y $di/dt(0^+) = v(0)/L = 120/0.25 = 480\,\text{A/s}$.
Valor final: $i(\infty) = 600/400 = 1.5\,\text{A}$, la corriente de 120 V por 80 Ω con el inductor en corto.
Con $\alpha = 0.625\,\text{s}^{-1}$ y $\omega_0 = 20\,\text{rad/s}$ la respuesta es subamortiguada, con $\omega_d = \sqrt{400 - 0.390625} = 19.990232\,\text{rad/s}$:

$$
A = 0 - 1.5 = -1.5,
\qquad
B = \frac{480 + 0.625 \cdot (-1.5)}{19.990232} = 23.964829
$$

$$
i(t) = 1.5 + e^{-0.625t}\left(-1.5\cos 19.99t + 23.96\sin 19.99t\right)\,\text{A}, \quad t > 0
$$

*Verificación.*
En $t = 0.1\,\text{s}$ la expresión da $i = 22.565189\,\text{A}$, $di/dt = -174.42254\,\text{A/s}$ y $d^2i/dt^2 = -8208.047\,\text{A/s}^2$, y $-8208.047 + 1.25 \cdot (-174.42254) + 400 \cdot 22.565189 = 600.0$.
La simulación de la netlist de la caja da $di/dt(0^+) = 480\,\text{A/s}$, leída como $v_b/L$ inmediatamente después de cerrar.
El apéndice G del libro imprime 0.125 como coeficiente de $di/dt$: el valor es $1/(80 \cdot 0.01) = 1.25\,\text{s}^{-1}$, con la coma desplazada; los otros dos coeficientes coinciden.
