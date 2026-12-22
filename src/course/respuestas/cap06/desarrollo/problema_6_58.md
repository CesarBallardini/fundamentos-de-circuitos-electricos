*Planteo.*
La corriente triangular de la figura 6.80 recorre un reactor de 3 H: sube de 0 a 2 A en 1 s, baja a 0 en el segundo siguiente y repite hasta $t = 6\,\text{s}$.
Se pide la tensión del reactor en $0 < t < 6\,\text{s}$.

*Ecuaciones.*
Con la convención pasiva,

$$
v = L\,\frac{di}{dt}
$$

y en cada tramo recto la pendiente es constante.

*Solución.*
Las pendientes son $+2\,\text{A/s}$ en los tramos de subida y $-2\,\text{A/s}$ en los de bajada:

$$
v = 3 \cdot (\pm 2) = \pm 6\,\text{V}
$$

La tensión es una onda cuadrada: 6 V en $0 < t < 1$, $2 < t < 3$ y $4 < t < 5\,\text{s}$, y $-6\,\text{V}$ en $1 < t < 2$, $3 < t < 4$ y $5 < t < 6\,\text{s}$.

*Verificación.*
Integrando la tensión: $i(t) = \tfrac{1}{3}\int_0^t v\,d\tau$ vale $\tfrac{1}{3} \cdot 6 \cdot 1 = 2\,\text{A}$ en $t = 1\,\text{s}$ y vuelve a 0 en $t = 2\,\text{s}$, porque cada par de tramos tiene área nula; se recupera el triángulo de la figura.
