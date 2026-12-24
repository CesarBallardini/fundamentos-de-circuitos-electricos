*Planteo.*
En la figura 8.69, la fuente de 20 V y el resistor de 30 Ω llegan al contacto $A$; el polo común de la llave lleva al inductor de 4 H y al resistor de 10 Ω, que baja a la línea inferior; el contacto $B$ lleva al capacitor de 0.25 F (tensión $v$, $+$ arriba), que también baja a la línea inferior.
En $t = 0$ la llave pasa de $A$ a $B$ sin interrumpir la corriente del inductor.
Se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, en cd, la corriente del inductor recorre el lazo de la fuente con 30 Ω y 10 Ω:

$$
i_L(0^-) = \frac{20}{30 + 10} = 0.5\,\text{A}
$$

El capacitor estaba desconectado y se toma descargado, $v(0) = 0$.
Para $t > 0$ queda el lazo serie del capacitor, el inductor y el de 10 Ω: $i_L$ sale del polo hacia el inductor, baja por el de 10 Ω y vuelve por la línea inferior al terminal $-$ del capacitor, así que

$$
0.25\,\frac{dv}{dt} = -i_L
$$

El lazo es un *RLC* en serie:

$$
\alpha = \frac{10}{2 \cdot 4} = 1.25\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{4 \cdot 0.25}} = 1\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $v(0^+) = 0$ y $dv/dt(0^+) = -0.5/0.25 = -2\,\text{V/s}$; valor final $v(\infty) = 0$, porque no queda fuente.
Con $\alpha > \omega_0$ la respuesta es sobreamortiguada, con raíces $-1.25 \pm \sqrt{1.5625 - 1} = -1.25 \pm 0.75$, es decir, $-0.5$ y $-2\,\text{s}^{-1}$:

$$
v = Ae^{-0.5t} + Be^{-2t},
\qquad
A + B = 0,
\qquad
-0.5A - 2B = -2
\quad\Rightarrow\quad
B = \frac{4}{3},
\quad
A = -\frac{4}{3}
$$

$$
v(t) = -1.333e^{-0.5t} + 1.333e^{-2t}\,\text{V}, \quad t > 0
$$

*Verificación.*
Balance de energía: el inductor guarda al principio $\tfrac{1}{2} \cdot 4 \cdot 0.5^2 = 0.5\,\text{J}$.
La corriente es $i_L = -0.25\,dv/dt = -\tfrac{1}{6}e^{-0.5t} + \tfrac{2}{3}e^{-2t}\,\text{A}$, y el de 10 Ω disipa $10\left(\tfrac{1}{36} - \tfrac{2}{9} \cdot \tfrac{1}{2.5} + \tfrac{4}{9} \cdot \tfrac{1}{4}\right) = 10 \cdot 0.05 = 0.5\,\text{J}$.
La simulación de la netlist de la caja da $v(\infty) = 0$.
