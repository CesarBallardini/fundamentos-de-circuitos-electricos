*Planteo.*
En la figura 8.123, el capacitor $C_1$ (tensión $v_o$, $+$ arriba) se conecta en $t = 0$, por la llave y el resistor $R_1$, al nodo superior derecho, del que bajan el resistor $R_2$ y el capacitor $C_2$ (tensión $v$, $+$ arriba).
Con $C_1 = 0.5\,\mu\text{F}$, $C_2 = 5\,\mu\text{F}$, $R_1 = 5\,\text{M}\Omega$, $R_2 = 2.5\,\text{M}\Omega$ y $v_o = 60u(t)$ V, se pide $v(t)$ para $t > 0$.
El dato $v_o = 60u(t)$ V se interpreta como $C_1$ cargado a 60 V cuando la llave se cierra en $t = 0$ (la flecha gira hacia el contacto); $C_2$ parte descargado.

*Ecuaciones.*
Con $v_1$ la tensión de $C_1$, la corriente de $R_1$ es $(v_1 - v)/R_1$:

$$
C_1\,\frac{dv_1}{dt} = -\frac{v_1 - v}{R_1},
\qquad
C_2\,\frac{dv}{dt} = \frac{v_1 - v}{R_1} - \frac{v}{R_2}
$$

Con $R_1C_1 = 2.5\,\text{s}$, $R_1C_2 = 25\,\text{s}$ y $R_2C_2 = 12.5\,\text{s}$, la matriz del sistema es $\begin{bmatrix} -0.4 & 0.4 \\ 0.04 & -0.12 \end{bmatrix}$, con traza $-0.52$ y determinante $0.032$:

$$
s^2 + 0.52s + 0.032 = 0,
\qquad
\alpha = 0.26\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{0.032} = 0.178885\,\text{rad/s}
$$

*Solución.*
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-0.26 \pm \sqrt{0.0676 - 0.032}$, es decir, $s_1 = -0.071320$ y $s_2 = -0.448680\,\text{s}^{-1}$.
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = (60 - 0)/(R_1C_2) = 60/25 = 2.4\,\text{V/s}$.
Valor final: $R_2$ descarga los dos capacitores, $v(\infty) = 0$.

$$
A + B = 0,
\qquad
s_1A + s_2B = 2.4
\quad\Rightarrow\quad
A = \frac{2.4}{0.377360} = 6.359987,
\quad
B = -6.359987
$$

$$
v(t) = 6.36e^{-0.07132t} - 6.36e^{-0.4487t}\,\text{V}, \quad t > 0
$$

La tensión $v$, análoga a la proporción del medicamento en el torrente sanguíneo, sube hasta un máximo de 3.778482 V en $t = \ln(s_2/s_1)/(s_1 - s_2) = 4.873677\,\text{s}$ y después vuelve a cero, a medida que $R_2$ la elimina.

*Verificación.*
Balance de energía: $C_1$ guarda al principio $\tfrac{1}{2} \cdot 0.5 \times 10^{-6} \cdot 60^2 = 0.9\,\text{mJ}$, y la integración numérica de la potencia de $R_1$ y $R_2$ da 0.900 mJ.
La simulación de la netlist de la caja da $v(\infty) = 0$.
