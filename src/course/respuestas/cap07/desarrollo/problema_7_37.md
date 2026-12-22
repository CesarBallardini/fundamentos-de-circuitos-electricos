*Planteo.*
Un circuito de primer orden queda descrito por $4\,dv/dt + v = 10$.
Se piden la constante de tiempo, el valor final $v(\infty)$ y $v(t)$ para $t \ge 0$ con $v(0) = 2$.

*Ecuaciones.*
La ecuación ya tiene la forma $\tau\,dv/dt + v = v(\infty)$, cuya solución es la respuesta de escalón:

$$
v(t) = v(\infty) + [v(0) - v(\infty)]\,e^{-t/\tau}
$$

*Solución.*
a) $\tau = 4\,\text{s}$.

b) En el estado final $dv/dt = 0$, así que $v(\infty) = 10\,\text{V}$.

c) Con $v(0) = 2$:

$$
v(t) = 10 + (2 - 10)\,e^{-t/4} = 10 - 8e^{-t/4}\,\text{V}, \quad t \ge 0
$$

*Verificación.*
$4\,dv/dt + v = 4 \cdot 2e^{-t/4} + 10 - 8e^{-t/4} = 10$, $v(0) = 2$ y $v \to 10$ cuando $t \to \infty$.
