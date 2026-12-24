*Planteo.*
En la figura 8.112, la entrada $v_{en}$ llega por el resistor $R_1$ al nodo $a$; el capacitor $C_2$ une $a$ con la entrada inversora, el resistor $R_2$ une esa entrada con la salida $v_o$, y el capacitor $C_1$ une $a$ con la salida; la entrada no inversora va a tierra.
Con $v_{en} = u(t)$ V, $R_1 = R_2 = 10\,\text{k}\Omega$ y $C_1 = C_2 = 100\,\mu\text{F}$, se pide $v_o(t)$ para $t > 0$; los capacitores se toman descargados en $t = 0$.

*Ecuaciones.*
La entrada inversora está en 0 V y no toma corriente: la corriente de $C_2$ recorre $R_2$,

$$
C_2\,\frac{dv_a}{dt} = \frac{0 - v_o}{R_2}
\quad\Rightarrow\quad
v_o = -R_2C_2\,\frac{dv_a}{dt}
$$

La LCK en $a$ es

$$
\frac{v_{en} - v_a}{R_1} = C_2\,\frac{dv_a}{dt} + C_1\,\frac{d(v_a - v_o)}{dt}
$$

Con $R_1C_1 = R_1C_2 = R_2C_2 = 1\,\text{s}$, $v_o = -dv_a/dt$ y la LCK queda $v_{en} - v_a = 2\,dv_a/dt + d^2v_a/dt^2$.

*Solución.*
Derivando $d^2v_a/dt^2 + 2\,dv_a/dt + v_a = v_{en}$ y cambiando el signo ($v_o = -dv_a/dt$):

$$
\frac{d^2v_o}{dt^2} + 2\,\frac{dv_o}{dt} + v_o = -\frac{dv_{en}}{dt}
$$

Con $\alpha = 1\,\text{s}^{-1}$ y $\omega_0 = 1\,\text{rad/s}$ la respuesta es críticamente amortiguada.
Para el escalón, con los capacitores descargados, $v_a(0^+) = 0$ y $v_o(0^+) = v_a - v_{C1} = 0$; entonces $dv_a/dt(0^+) = 0$ y $dv_o/dt(0^+) = -d^2v_a/dt^2(0^+) = -(1 - 0 - 0) = -1\,\text{V/s}$.
Para $t > 0$ el lado derecho es nulo y $v_o(\infty) = 0$; con $v_o = (A + Bt)e^{-t}$, $A = 0$ y $B = -1$:

$$
v_o(t) = -te^{-t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Por otro camino: $v_a = 1 - (1 + t)e^{-t}$ cumple $v_a'' + 2v_a' + v_a = 1$ con $v_a(0) = v_a'(0) = 0$, y $v_o = -dv_a/dt = -te^{-t}$.
La función de transferencia es $V_o/V_{en} = -s/(s + 1)^2$; con $V_{en} = 1/s$, $V_o = -1/(s + 1)^2$, cuya inversa es $-te^{-t}$.
La simulación de la netlist de la caja da $v_o(\infty) = 0$.
