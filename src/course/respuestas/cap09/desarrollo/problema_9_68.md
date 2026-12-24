*Planteo.*
En la figura 9.75, entre los terminales hay tres ramas en paralelo: el resistor de 5 Ω en serie con la reactancia de $-j2\,\Omega$, el resistor de 3 Ω en serie con la reactancia de $j1\,\Omega$, y la reactancia de $-j4\,\Omega$.
Se pide $\mathbf{Y}_{\text{eq}}$.

*Ecuaciones.*
En paralelo, las admitancias de las ramas se suman:

$$
\mathbf{Y}_{\text{eq}} = \frac{1}{5 - j2} + \frac{1}{3 + j1} + \frac{1}{-j4}
$$

*Solución.*

$$
\frac{1}{5 - j2} = \frac{5 + j2}{29} = 0.172414 + j0.0689655\,\text{S},
\qquad
\frac{1}{3 + j1} = \frac{3 - j1}{10} = 0.3 - j0.1\,\text{S},
\qquad
\frac{1}{-j4} = j0.25\,\text{S}
$$

$$
\mathbf{Y}_{\text{eq}} = 0.472414 + j0.218966 = 0.520693\angle 24.8679^\circ\,\text{S}
$$

*Verificación.*
Por impedancias: $(5 - j2) \parallel (3 + j1) = \dfrac{17 - j1}{8 - j1} = 2.10769 + j0.138462\,\Omega$, y su paralelo con $-j4\,\Omega$ da $1.74245 - j0.807631\,\Omega$, cuya inversa es $0.472414 + j0.218966\,\text{S}$.
La parte real, 0.472414 S, es la suma de las conductancias de las dos ramas resistivas, $5/29 + 3/10$.
La netlist de la caja simula la red a 1 rad/s con una fuente de prueba de 1 A y toma la inversa de la tensión: da la misma admitancia.
