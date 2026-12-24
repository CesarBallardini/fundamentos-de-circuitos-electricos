*Planteo.*
En la figura 8.89, la fuente de 100 V y el resistor de 20 Ω llegan al nodo $p$; de $p$ a $r$ van en paralelo el resistor de 5 Ω de arriba y la llave; de $r$ baja el resistor de 5 Ω de abajo, y de $r$ salen el inductor de 1 H y el capacitor de 1/25 F hasta la línea inferior, con $i$ hacia abajo.
El cable de la llave cruza en recto la vertical de los dos 5 Ω: es una unión, así que la llave queda en paralelo con el de 5 Ω de arriba.
La flecha gira hacia el contacto: la llave se cierra en $t = 0$.
Se pide $i(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, con la llave abierta y en cd, el capacitor no conduce: $i = 0$, y su tensión ($+$ arriba) es la de $r$ en el divisor de 20 + 5 Ω y 5 Ω:

$$
v_C(0^-) = 100 \cdot \frac{5}{20 + 5 + 5} = 16.666667\,\text{V},
\qquad
i(0^-) = 0
$$

Para $t > 0$ la llave pone en corto el de 5 Ω de arriba, y la red vista desde $r$ equivale a

$$
V_{Th} = 100 \cdot \frac{5}{20 + 5} = 20\,\text{V},
\qquad
R_{Th} = \frac{20 \cdot 5}{20 + 5} = 4\,\Omega
$$

Queda un *RLC* en serie con esa fuente:

$$
1 \cdot \frac{di}{dt} = 20 - 4i - v_C,
\qquad
\alpha = \frac{4}{2 \cdot 1} = 2\,\text{s}^{-1},
\qquad
\omega_0 = \frac{1}{\sqrt{1/25}} = 5\,\text{rad/s}
$$

*Solución.*
Valores iniciales: $i(0^+) = 0$ y $di/dt(0^+) = 20 - 16.666667 = 3.333333\,\text{A/s}$; valor final $i(\infty) = 0$, porque el capacitor corta la corriente continua.
Con $\alpha < \omega_0$ la respuesta es subamortiguada, con $\omega_d = \sqrt{25 - 4} = 4.582576\,\text{rad/s}$: $A = 0$ y $B = 3.333333/4.582576 = 0.727393$:

$$
i(t) = 0.7274e^{-2t}\sin 4.583t\,\text{A}, \quad t > 0
$$

*Verificación.*
La carga que recibe el capacitor debe llevarlo de 16.666667 V a los 20 V de Thevenin: $25\int_0^\infty i\,dt = 25 \cdot 0.727393 \cdot \dfrac{\omega_d}{\alpha^2 + \omega_d^2} = 25 \cdot 0.727393 \cdot \dfrac{4.582576}{25} = 3.333333\,\text{V}$, que es la diferencia.
La simulación de la netlist de la caja da $i(\infty) = 0$ y $\omega_d = 4.58257\,\text{rad/s}$.
