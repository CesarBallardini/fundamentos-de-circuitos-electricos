*Planteo.*
En la figura 7.142, la fuente de 108 V ($+$ arriba) llega al polo común de la llave; el contacto $a$ sigue por el resistor de 6 Ω y el contacto $b$ por el de 3 Ω, y los dos resistores se unen en el nodo $n$.
De $n$ bajan el resistor de 6 Ω y la rama del resistor de 4 Ω con el inductor de 2 H, con $i(t)$ hacia abajo.
La llave pasa de $a$ a $b$ en $t = 0$; se pide $i(t)$ para $t > 0$ por simulación, con ngspice y la netlist de la caja de código.

*Ecuaciones.*
Análisis a mano, con el inductor en cortocircuito en cd.
Antes, por $a$: el nodo $n$ ve $6 \parallel 4 = 2.4\,\Omega$, y

$$
v_n = 108 \cdot \frac{2.4}{6 + 2.4} = 30.857143\,\text{V},
\qquad
i(0) = \frac{v_n}{4}
$$

Después, por $b$: el Thevenin visto desde $n$ es

$$
V_{Th} = 108 \cdot \frac{6}{3 + 6} = 72\,\text{V},
\qquad
R_{Th} = 3 \parallel 6 = 2\,\Omega
$$

y el inductor ve $2 + 4 = 6\,\Omega$: $i(\infty) = 72/6$ y $\tau = 2/6$.
En la netlist, la llave de dos vías son dos interruptores complementarios que conmutan en $t = 1\,\text{ns}$, y una fuente de 0 V en serie con el inductor mide $i$.

*Solución.*
A mano:

$$
i(0) = 7.714286\,\text{A},
\qquad
i(\infty) = 12\,\text{A},
\qquad
\tau = 0.333333\,\text{s}
$$

$$
i(t) = 12 - 4.286e^{-3t}\,\text{A}, \quad t > 0
$$

La simulación da $i(0^+) = 7.7143\,\text{A}$, $i(0.1) = 8.82506\,\text{A}$, $i(0.4) = 10.7092\,\text{A}$, $i(7) = 12.0\,\text{A}$ y $\tau = 0.333333\,\text{s}$.

*Verificación.*
La expresión analítica da $i(0.1) = 12 - 4.285714e^{-0.3} = 8.825065\,\text{A}$ e $i(0.4) = 12 - 4.285714e^{-1.2} = 10.709168\,\text{A}$, que coinciden con la simulación.
