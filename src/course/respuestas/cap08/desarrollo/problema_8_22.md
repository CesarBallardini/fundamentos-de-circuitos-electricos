*Planteo.*
En el esquema, el resistor de 2 kΩ, el inductor $L$ y el capacitor $C$ están en paralelo.
Se piden $L$ y $C$ para que la ecuación característica sea $s^2 + 100s + 10^6 = 0$.

*Ecuaciones.*
En el *RLC* en paralelo, la LCK en el nodo superior da la ecuación característica

$$
s^2 + \frac{1}{RC}\,s + \frac{1}{LC} = 0
$$

y se igualan sus coeficientes con los dados.

*Solución.*

$$
\frac{1}{RC} = 100
\quad\Rightarrow\quad
C = \frac{1}{100 \cdot 2000} = 5\,\mu\text{F}
$$

$$
\frac{1}{LC} = 10^6
\quad\Rightarrow\quad
L = \frac{1}{10^6 \cdot 5 \times 10^{-6}} = 0.2\,\text{H}
$$

*Verificación.*
Con esos valores, $1/(2000 \cdot 5 \times 10^{-6}) = 100\,\text{s}^{-1}$ y $1/(0.2 \cdot 5 \times 10^{-6}) = 10^6\,\text{s}^{-2}$, los coeficientes pedidos.
Entonces $\alpha = 50\,\text{s}^{-1}$ y $\omega_0 = 1000\,\text{rad/s}$: la respuesta del diseño es subamortiguada, con raíces $-50 \pm j998.749$.
