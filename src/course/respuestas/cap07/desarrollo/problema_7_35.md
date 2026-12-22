*Planteo.*
Se piden las soluciones de dos ecuaciones diferenciales homogéneas de primer orden: a) $dv/dt + 2v = 0$ con $v(0) = -1\,\text{V}$; b) $2\,di/dt - 3i = 0$ con $i(0) = 2$.

*Ecuaciones.*
Una ecuación $dx/dt = s\,x$ tiene por solución $x(t) = x(0)\,e^{st}$.
En a), $dv/dt = -2v$, así que $s = -2$; en b), $di/dt = \tfrac{3}{2}i$, así que $s = 1.5$.

*Solución.*

$$
\text{a)}\quad v(t) = -e^{-2t}\,\text{V},
\qquad
\text{b)}\quad i(t) = 2e^{1.5t}
$$

La solución de a) decae con $\tau = 0.5\,\text{s}$.
La de b) crece sin límite: el coeficiente positivo de la ecuación corresponde a una resistencia equivalente negativa, que sólo puede aparecer con una fuente dependiente que entrega energía.

*Verificación.*
a) $dv/dt + 2v = 2e^{-2t} - 2e^{-2t} = 0$ y $v(0) = -1$.
b) $2\,di/dt - 3i = 2 \cdot 3e^{1.5t} - 6e^{1.5t} = 0$ e $i(0) = 2$.
