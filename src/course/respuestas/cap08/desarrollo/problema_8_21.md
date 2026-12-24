*Planteo.*
En la figura 8.75, la fuente de 24 V, el resistor de 12 Ω y la llave llegan al nodo $a$, donde el cable de la llave cruza la vertical del 15 Ω y el 60 Ω; ese cruce es una unión.
De $a$ bajan a la línea inferior el resistor de 60 Ω, la rama de 15 Ω y 25 Ω en serie (por arriba y por la derecha), y la rama del resistor de 6 Ω, el inductor de 3 H y el capacitor de 1/27 F (tensión $v$, $+$ arriba).
La llave se abre en $t = 0$; se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Las dos ramas resistivas suman $60 \parallel (15 + 25) = 60 \parallel 40 = 24\,\Omega$ entre $a$ y la referencia.
Para $t < 0$, en cd, la rama del capacitor no conduce, y $v$ es la tensión de $a$ en el divisor de 12 Ω y 24 Ω:

$$
v(0^-) = 24 \cdot \frac{24}{12 + 24} = 16\,\text{V},
\qquad
i_L(0^-) = 0
$$

Para $t > 0$ la rama del capacitor queda cerrada por los 24 Ω: un *RLC* en serie con $R = 6 + 24 = 30\,\Omega$:

$$
\alpha = \frac{30}{2 \cdot 3} = 5\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{3/27}} = 3\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 16\,\text{V}$ y $dv/dt(0^+) = i_L(0^+)/C = 0$; valor final $v(\infty) = 0$.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-5 \pm \sqrt{25 - 9} = -5 \pm 4$, es decir, $-1$ y $-9\,\text{s}^{-1}$:

$$
A + B = 16,
\qquad
-A - 9B = 0
\quad\Rightarrow\quad
A = 18,
\quad
B = -2
$$

$$
v(t) = 18e^{-t} - 2e^{-9t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Balance de energía: el capacitor guarda al principio $\tfrac{1}{2} \cdot \tfrac{1}{27} \cdot 16^2 = 4.740741\,\text{J}$.
La corriente de la rama es $C\,dv/dt = -\tfrac{2}{3}\left(e^{-t} - e^{-9t}\right)\,\text{A}$, y los 30 Ω disipan $30 \cdot \tfrac{4}{9}\left(\tfrac{1}{2} - \tfrac{2}{10} + \tfrac{1}{18}\right) = 4.740741\,\text{J}$.
La simulación de la netlist de la caja da $v(0^+) = 16\,\text{V}$ y $v(\infty) = 0$.
