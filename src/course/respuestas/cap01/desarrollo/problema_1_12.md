*Planteo.*
La corriente por un elemento está definida por tramos: $3t$ A entre 0 y 6 s, 18 A entre 6 y 10 s, $-12$ A entre 10 y 15 s y 0 desde 15 s.
Se pide la gráfica de la carga acumulada entre 0 y 20 s; la carga parte de cero.
La gráfica queda definida por la expresión de $q(t)$ en cada tramo y sus valores en los quiebres.
No hay circuito: sólo la relación entre corriente y carga.

*Ecuaciones.*
En cada tramo se integra desde su comienzo y se suma la carga acumulada hasta allí:

$$
q(t) = q(t_k) + \int_{t_k}^{t} i(\tau)\,d\tau, \qquad t_k \le t < t_{k+1}
$$

*Solución.*

$$
\begin{aligned}
0 \le t < 6\,\text{s}\text{:}\quad & q = \int_0^t 3\tau\,d\tau = 1.5t^2\,\text{C}, & q(6) &= 54\,\text{C} \\
6 \le t < 10\,\text{s}\text{:}\quad & q = 54 + 18(t - 6)\,\text{C}, & q(10) &= 126\,\text{C} \\
10 \le t < 15\,\text{s}\text{:}\quad & q = 126 - 12(t - 10)\,\text{C}, & q(15) &= 66\,\text{C} \\
15 \le t \le 20\,\text{s}\text{:}\quad & q = 66\,\text{C}
\end{aligned}
$$

La gráfica es un arco de parábola de 0 a 54 C, una recta que sube hasta 126 C, una recta que baja hasta 66 C y un tramo horizontal en 66 C.

*Verificación.*
La derivada de cada tramo devuelve la corriente dada: $3t$, 18, $-12$ y 0 A.
Las expresiones coinciden en los quiebres (la carga no salta): $1.5 \cdot 6^2 = 54$, $54 + 18 \cdot 4 = 126$ y $126 - 12 \cdot 5 = 66$.
La carga final es también la suma de las áreas con signo bajo $i(t)$: el triángulo $\tfrac{1}{2} \cdot 6 \cdot 18 = 54\,\text{C}$, el rectángulo $18 \cdot 4 = 72\,\text{C}$ y el rectángulo negativo $-12 \cdot 5 = -60\,\text{C}$, en total 66 C.
