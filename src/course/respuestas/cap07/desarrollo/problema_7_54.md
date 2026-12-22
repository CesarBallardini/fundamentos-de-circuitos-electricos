*Planteo.*
En la figura 7.120 *a*), entre el nodo superior y la línea inferior hay cuatro ramas en paralelo: la fuente de 2 A (flecha hacia arriba), el resistor de 4 Ω, el resistor de 12 Ω en serie con la llave, y el resistor de 4 Ω en serie con el inductor de 3.5 H, con $i$ hacia abajo.
En la figura 7.120 *b*), las ramas en paralelo son la fuente de 10 V ($+$ arriba) en serie con 2 Ω, la fuente de 24 V ($+$ arriba) en serie con la llave y 6 Ω, y el inductor de 2 H en serie con 3 Ω, con $i$ hacia abajo.
Según las flechas, las dos llaves se cierran en $t = 0$; se pide la corriente del inductor para $t < 0$ y $t > 0$.

*Ecuaciones.*
En cd el inductor es un cortocircuito; para $t > 0$, $i(t) = i(\infty) + [i(0) - i(\infty)]e^{-t/\tau}$ con $\tau = L/R_{Th}$.

a) Antes, la fuente se reparte entre el de 4 Ω y la rama de 4 Ω: $i(0) = 2 \cdot 4/(4 + 4)$.
Después, el de 12 Ω queda en paralelo con el de 4 Ω, $4 \parallel 12 = 3\,\Omega$, y

$$
i(\infty) = 2 \cdot \frac{3}{3 + 4},
\qquad
R_{Th} = 4 + 3 = 7\,\Omega,
\qquad
\tau = \frac{3.5}{7}
$$

b) Antes, sólo la fuente de 10 V alimenta la rama del inductor: $i(0) = 10/(2 + 3)$.
Después, las dos ramas de fuente se reducen a un Thevenin (Millman):

$$
V_{Th} = \frac{10/2 + 24/6}{1/2 + 1/6} = 13.5\,\text{V},
\qquad
R_{Th} = 2 \parallel 6 = 1.5\,\Omega
$$

y el inductor ve $1.5 + 3 = 4.5\,\Omega$: $i(\infty) = 13.5/4.5$ y $\tau = 2/4.5$.

*Solución.*
a)

$$
i = 1\,\text{A}\ (t < 0),
\qquad
\tau = 0.5\,\text{s},
\qquad
i(t) = 0.8571 + 0.1429e^{-2t}\,\text{A}\ (t > 0)
$$

con $i(\infty) = 6/7 = 0.857143\,\text{A}$.

b)

$$
i = 2\,\text{A}\ (t < 0),
\qquad
\tau = 0.444444\,\text{s},
\qquad
i(t) = 3 - e^{-2.25t}\,\text{A}\ (t > 0)
$$

*Verificación.*
Tensión del inductor en $t = 0^+$, por la LCK, comparada con $L\,di/dt$.
a) Con $i = 1\,\text{A}$, la LCK en el nodo superior, $2 = v/4 + v/12 + 1$, da $v = 3\,\text{V}$; el inductor tiene $3 - 4 \cdot 1 = -1\,\text{V}$, y $3.5 \cdot (-2 \cdot 0.142857) = -1\,\text{V}$.
b) Con $i = 2\,\text{A}$, la LCK, $(10 - v)/2 + (24 - v)/6 = 2$, da $v = 10.5\,\text{V}$; el inductor tiene $10.5 - 3 \cdot 2 = 4.5\,\text{V}$, y $2 \cdot 2.25 = 4.5\,\text{V}$.
En régimen de b), el nodo superior queda a $3 \cdot 3 = 9\,\text{V}$, y las ramas de fuente entregan $(10 - 9)/2 + (24 - 9)/6 = 0.5 + 2.5 = 3\,\text{A}$.
