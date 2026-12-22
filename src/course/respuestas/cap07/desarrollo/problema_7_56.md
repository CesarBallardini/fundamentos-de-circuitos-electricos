*Planteo.*
En la figura 7.122, la fuente de 2 A (flecha hacia arriba) y el resistor de 12 Ω están en paralelo a la izquierda, y la llave, que según la flecha se abre en $t = 0$, los une con el nodo $b$.
De $b$ bajan el resistor de 20 Ω y la rama del resistor de 6 Ω con el inductor de 0.5 H (tensión $v$, $+$ arriba, y corriente $i$ hacia abajo), y sale el resistor de 5 Ω hacia la fuente de 20 V ($+$ arriba).
Se pide $v(t)$ para $t > 0$.

*Ecuaciones.*
Para $t < 0$, con el inductor en cortocircuito, la LCK en $b$ es

$$
v_b\left(\frac{1}{12} + \frac{1}{20} + \frac{1}{6} + \frac{1}{5}\right) = 2 + \frac{20}{5}
$$

Para $t > 0$, sin la rama de la fuente de corriente, el resto visto desde $b$ es el Thevenin del de 20 Ω y la rama de 5 Ω y 20 V:

$$
V_{Th} = 20 \cdot \frac{20}{20 + 5} = 16\,\text{V},
\qquad
R_{Th} = 20 \parallel 5 = 4\,\Omega
$$

El inductor ve $4 + 6 = 10\,\Omega$, y $v = L\,di/dt$.

*Solución.*
Antes: $0.5v_b = 6$, $v_b = 12\,\text{V}$ e $i(0) = 12/6 = 2\,\text{A}$.
Después:

$$
i(\infty) = \frac{16}{10} = 1.6\,\text{A},
\qquad
\tau = \frac{0.5}{10} = 0.05\,\text{s},
\qquad
i(t) = 1.6 + 0.4e^{-20t}\,\text{A}
$$

$$
v(t) = 0.5 \cdot 0.4 \cdot (-20)e^{-20t} = -4e^{-20t}\,\text{V}, \quad t > 0
$$

con $v(0^+) = -4\,\text{V}$ y $v(\infty) = 0$.

*Verificación.*
En $t = 0^+$, por la LTK en el circuito de después: con $i = 2\,\text{A}$, el Thevenin da $v_b = 16 - 4 \cdot 2 = 8\,\text{V}$ y $v = v_b - 6i = 8 - 12 = -4\,\text{V}$, el mismo valor que $L\,di/dt$.
