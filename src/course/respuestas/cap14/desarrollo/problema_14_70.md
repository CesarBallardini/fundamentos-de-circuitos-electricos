*Planteo.*
En la figura 14.95, el filtro Butterworth de segundo orden lleva $R_1$ de la entrada al nodo $a$, $R_2$ de $a$ al nodo $b$, $C_2$ de $b$ a tierra y $C_1$ de $a$ a la salida; el amplificador es un seguidor con su entrada no inversora en $b$, así que $\mathbf{V}_o = \mathbf{V}_b$.
Se pide a) la función de transferencia $\mathbf{V}_o/\mathbf{V}_i$, con los elementos literales, y b) mostrar que es un pasabajas.

*Ecuaciones.*
LCK en $b$, donde la entrada del amplificador no toma corriente:

$$
\frac{\mathbf{V}_a - \mathbf{V}_b}{R_2} = sC_2\mathbf{V}_b
\quad\Rightarrow\quad
\mathbf{V}_a = \mathbf{V}_b(1 + sR_2C_2)
$$

LCK en $a$, con $\mathbf{V}_o = \mathbf{V}_b$:

$$
\frac{\mathbf{V}_i - \mathbf{V}_a}{R_1} = \frac{\mathbf{V}_a - \mathbf{V}_b}{R_2} + sC_1(\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
a) Al multiplicar la segunda por $R_1$ y reemplazar $\mathbf{V}_a$,

$$
\mathbf{V}_i = \mathbf{V}_b\left[(1 + sR_2C_2)\left(1 + \frac{R_1}{R_2} + sR_1C_1\right) - \frac{R_1}{R_2} - sR_1C_1\right] = \mathbf{V}_b\left[1 + s(R_1 + R_2)C_2 + s^2R_1R_2C_1C_2\right]
$$

$$
\mathbf{H}(s) = \frac{1}{s^2R_1R_2C_1C_2 + s(R_1 + R_2)C_2 + 1}
$$

b) $\mathbf{H}(0) = 1$ y $\mathbf{H}(\infty) = 0$, con dos polos y ningún cero: un pasabajas de segundo orden, que cae 40 dB/década por encima de $\omega_0 = 1/\sqrt{R_1R_2C_1C_2}$.

*Verificación.*
Casos límite en el circuito: en cd los capacitores son circuitos abiertos, no hay corriente por $R_1$ ni $R_2$ y $\mathbf{V}_o = \mathbf{V}_i$; a frecuencia muy alta $C_2$ pone a tierra el nodo $b$ y $\mathbf{V}_o \to 0$.
Con datos supuestos, $R_1 = R_2 = 1\,\text{k}\Omega$, $C_1 = 2\,\mu\text{F}$ y $C_2 = 1\,\mu\text{F}$, la fórmula da $\omega_0 = 707.107\,\text{rad/s}$ y $\mathbf{H}(j\omega_0) = -j0.707107$, el corte de 3 dB de un Butterworth; las dos ecuaciones de nodo resueltas numéricamente dan el mismo valor, y en $\omega = 500\,\text{rad/s}$ las dos vías dan $0.4 - j0.8$.
