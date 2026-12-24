*Planteo.*
En la figura 8.103, la fuente de 16 V y la llave llegan al nodo superior $a$, del que bajan a la línea inferior dos ramas: el resistor de 12 Ω con el capacitor de 1/36 F (corriente $i_x$, hacia abajo), y el resistor de 8 Ω (tensión $v_R$, $+$ arriba) con el inductor de 1 H.
La llave, cerrada mucho tiempo, se abre en $t = 0$; se piden la ecuación característica, $i_x$ y $v_R$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, el capacitor está abierto y el inductor es un corto:

$$
i_L(0^-) = \frac{16}{8} = 2\,\text{A}\ (\text{hacia abajo}),
\qquad
v_C(0^-) = 16\,\text{V}
$$

Para $t > 0$ las dos ramas forman un lazo *RLC* en serie con $R = 12 + 8 = 20\,\Omega$; la corriente $i_L$ baja por la rama del inductor y sube por la del capacitor, así que $i_x = -i_L$ y $v_R = 8i_L$:

$$
1 \cdot \frac{di_L}{dt} = v_C - 20i_L,
\qquad
\frac{1}{36}\,\frac{dv_C}{dt} = -i_L
$$

*Solución.*
a) La ecuación característica es $s^2 + (R/L)s + 1/(LC) = 0$:

$$
s^2 + 20s + 36 = 0,
\qquad
\alpha = 10\,\text{s}^{-1},
\qquad
\omega_0 = 6\,\text{rad/s}
$$

b) Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-10 \pm 8$: $s_1 = -2$ y $s_2 = -18\,\text{s}^{-1}$.
Valores iniciales: $i_L(0^+) = 2\,\text{A}$ y $di_L/dt(0^+) = 16 - 20 \cdot 2 = -24\,\text{A/s}$; valor final cero.

$$
A + B = 2,
\qquad
-2A - 18B = -24
\quad\Rightarrow\quad
A = 0.75,
\quad
B = 1.25
$$

$$
i_x(t) = -0.75e^{-2t} - 1.25e^{-18t}\,\text{A},
\qquad
v_R(t) = 8i_L = 6e^{-2t} + 10e^{-18t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Balance de energía: al abrir, el inductor guarda $\tfrac{1}{2} \cdot 1 \cdot 2^2 = 2\,\text{J}$ y el capacitor $\tfrac{1}{2} \cdot \tfrac{1}{36} \cdot 16^2 = 3.555556\,\text{J}$; los 20 Ω disipan $20\int_0^\infty (0.75e^{-2t} + 1.25e^{-18t})^2\,dt = 5.555556\,\text{J}$, la suma.
La simulación de la netlist de la caja da $i_x(0^+) = -2\,\text{A}$, $v_R(0^+) = 16\,\text{V}$ y valores finales nulos.
