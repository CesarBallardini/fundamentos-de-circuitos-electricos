*Planteo.*
En la figura 8.116, la fuente $13u(t)$ A (flecha hacia arriba) y el resistor de 6 Ω van del nodo $a$ a la línea inferior; el capacitor de 0.4 F une $a$ con el nodo $b$, del que baja el resistor de 20 Ω (tensión $v$, $+$ arriba); el inductor de 1 H y el resistor de 6 Ω llevan de $b$ a la fuente $39u(t)$ V ($+$ arriba).
Se pide $v(t)$ para $0 < t < 4\,\text{s}$; el libro pide *PSpice*, aquí se usa ngspice, y la respuesta se obtiene también en forma analítica.

*Ecuaciones.*
Antes de $t = 0$ las dos fuentes valen cero y todo está en reposo.
Las variables de estado son $v_C = v_a - v_b$ e $i_L$ (de $b$ hacia la fuente de 39 V).
La LCK en $a$, con $v_a = v_C + v_b$ y la corriente del capacitor igual a $v_b/20 + i_L$, da $v_b$:

$$
13 = \frac{v_C + v_b}{6} + \frac{v_b}{20} + i_L
\quad\Rightarrow\quad
v_b = \frac{60}{13}\left(13 - \frac{v_C}{6} - i_L\right)
$$

$$
0.4\,\frac{dv_C}{dt} = \frac{v_b}{20} + i_L,
\qquad
1 \cdot \frac{di_L}{dt} = v_b - 6i_L - 39
$$

La matriz del sistema, $\begin{bmatrix} -0.096154 & 1.923077 \\ -0.769231 & -10.615385 \end{bmatrix}$, tiene traza $-10.711538$ y determinante $2.5$:

$$
\alpha = 5.355769\,\text{s}^{-1},
\qquad
\omega_0 = \sqrt{2.5} = 1.581139\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v_C(0^+) = 0$ e $i_L(0^+) = 0$, así que $v(0^+) = v_b(0^+) = \tfrac{60}{13} \cdot 13 = 60\,\text{V}$: la tensión salta en $0^+$ porque las fuentes entran de golpe.
Las derivadas en $0^+$ son $dv_C/dt = 3/0.4 = 7.5\,\text{V/s}$ y $di_L/dt = 60 - 39 = 21\,\text{A/s}$, así que

$$
\frac{dv}{dt}(0^+) = -\frac{60}{13}\left(\frac{7.5}{6} + 21\right) = -102.692308\,\text{V/s}
$$

Valor final: en cd el capacitor está abierto y el inductor es un corto; el de 20 Ω y la rama de 6 Ω con 39 V forman un divisor, $v(\infty) = 39 \cdot 20/26 = 30\,\text{V}$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $s_1 = -0.238713$ y $s_2 = -10.472825\,\text{s}^{-1}$:

$$
A + B = 60 - 30 = 30,
\qquad
s_1A + s_2B = -102.692308
\quad\Rightarrow\quad
A = 20.665442,
\quad
B = 9.334558
$$

$$
v(t) = 30 + 20.67e^{-0.2387t} + 9.335e^{-10.47t}\,\text{V}, \quad t > 0
$$

*Verificación.*
La ecuación de $v$ es $d^2v/dt^2 + 10.711538\,dv/dt + 2.5v = 75$; en $t = 1\,\text{s}$ la expresión da $v = 46.277211\,\text{V}$, $dv/dt = -3.888286\,\text{V/s}$ y $d^2v/dt^2 = 0.956494\,\text{V/s}^2$, y $0.956494 + 10.711538 \cdot (-3.888286) + 2.5 \cdot 46.277211 = 75.000$.
La simulación de la netlist de la caja da $v(0^+) = 60\,\text{V}$ y $v(\infty) = 30\,\text{V}$.
La figura G.19 del apéndice G del libro parte de $-60\,\text{V}$, pasa por unos $-7\,\text{V}$ en 1 s y llega a 12 V en 4 s: es la curva del circuito con la fuente de 13 A invertida; con la flecha hacia arriba de la figura 8.116, $v(0^+) = 60\,\text{V}$ y $v$ tiende a 30 V.
