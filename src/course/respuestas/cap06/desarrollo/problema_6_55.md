*Planteo.*
En las dos redes de la figura 6.77 todos los reactores valen $L$; se pide $L_{eq}$ en los terminales.
En a), un reactor en serie lleva del terminal superior a un nodo $N$; de $N$ a la línea inferior hay dos ramas: dos reactores en serie y dos reactores en paralelo.
En b), el marco rectangular es un conductor, un solo nodo $F$; cada terminal está en un vértice interior unido a $F$ por dos reactores (uno hacia arriba y otro hacia abajo), y un reactor central une los dos vértices.

*Ecuaciones.*
Reglas de serie (suma) y de paralelo (inversa de la suma de inversas).

*Solución.*
a) Las dos ramas de $N$ a tierra valen $2L$ y $L/2$:

$$
\frac{2L \cdot L/2}{2L + L/2} = \frac{L^2}{2.5L} = 0.4L,
\qquad
L_{eq} = L + 0.4L = 1.4L
$$

b) Cada vértice queda unido a $F$ por dos reactores en paralelo, $L/2$; el camino de un terminal a otro por el marco vale $L/2 + L/2 = L$, en paralelo con el reactor central:

$$
L_{eq} = \frac{L \cdot L}{L + L} = 0.5L
$$

*Verificación.*
En a), con $L = 1\,\text{H}$ y una corriente que crece a 1 A/s, el nodo $N$ queda en 0.4 V: la rama de 2 H toma 0.2 A/s y la de 0.5 H 0.8 A/s, que suman 1 A/s.
En b), por simetría $F$ queda a mitad de tensión entre los dos terminales; la corriente se reparte por igual entre el reactor central y el camino por el marco, como corresponde a dos ramas de $L$.
