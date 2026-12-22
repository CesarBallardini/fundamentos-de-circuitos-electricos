*Planteo.*
En la figura 7.96 *a*), entre la línea superior y la inferior hay tres ramas: el resistor $R_1$, el resistor $R_2$ en serie con el inductor $L$, y el resistor $R_3$.
En la figura 7.96 *b*), los inductores $L_1$ y $L_2$ bajan de la línea superior hasta un cable horizontal, que es un solo nodo $M$; de $M$ bajan $R_1$ y $R_2$ a la línea inferior, y $R_3$ une directamente la línea superior con la inferior.
Se pide la constante de tiempo de cada circuito, en forma simbólica.

*Ecuaciones.*
En los dos, $\tau = L_{eq}/R_{Th}$, con la inductancia equivalente y la resistencia que ella ve.
En a), desde los terminales del inductor se ve $R_2$ en serie con el paralelo de $R_1$ y $R_3$.
En b), $L_1$ y $L_2$ unen los mismos nodos (la línea superior y $M$), así que están en paralelo; también $R_1$ y $R_2$ (entre $M$ y la línea inferior); el lazo se cierra por $R_3$, en serie con ese paralelo.

*Solución.*

$$
\text{a)}\quad
\tau = \frac{L}{R_2 + \dfrac{R_1R_3}{R_1 + R_3}}
$$

$$
\text{b)}\quad
\tau = \frac{\dfrac{L_1L_2}{L_1 + L_2}}{R_3 + \dfrac{R_1R_2}{R_1 + R_2}}
$$

*Verificación.*
Las dos expresiones tienen unidades de H/Ω = s.
Casos límite de a): con $R_3 \to \infty$ queda un solo lazo de $R_1$, $R_2$ y $L$, y la fórmula da $L/(R_1 + R_2)$; con $R_1 = 0$, el inductor ve sólo $R_2$, y da $L/R_2$.
Caso límite de b): con $R_2 \to \infty$ queda el lazo de $L_1 \parallel L_2$, $R_1$ y $R_3$, y la fórmula da $(L_1 \parallel L_2)/(R_1 + R_3)$.
Con valores de prueba, $R_1 = 2\,\Omega$, $R_2 = 3\,\Omega$, $R_3 = 6\,\Omega$, $L = 1\,\text{H}$, a) da $1/(3 + 1.5) = 0.22222\,\text{s}$; con $L_1 = 1\,\text{H}$ y $L_2 = 4\,\text{H}$, b) da $0.8/(6 + 1.2) = 0.11111\,\text{s}$.
Para a), la misma instancia resuelta por la ecuación del lazo: la corriente $i_L$ del inductor vuelve por $R_1 \parallel R_3 = 1.5\,\Omega$, así que $L\,di_L/dt = -(3 + 1.5)\,i_L$ y $\tau = 1/4.5 = 0.22222\,\text{s}$.
