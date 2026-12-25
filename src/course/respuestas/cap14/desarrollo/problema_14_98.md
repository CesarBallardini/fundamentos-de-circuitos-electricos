*Planteo.*
Una curva resonante tiene sus puntos de media potencia en 432 Hz y 454 Hz, y el circuito tiene $Q = 20$; se pide la frecuencia de resonancia.
Errata del enunciado: $Q \cdot B = 440\,\text{Hz}$ no coincide con $\sqrt{432 \cdot 454} = 442.9\,\text{Hz}$; se toma $f_0 = QB = 440\,\text{Hz}$.

*Ecuaciones.*
El ancho de banda es la distancia entre los puntos de media potencia, y el factor de calidad lo relaciona con la resonancia:

$$
B = f_2 - f_1,
\qquad
Q = \frac{f_0}{B}
$$

*Solución.*

$$
B = 454 - 432 = 22\,\text{Hz},
\qquad
f_0 = QB = 20 \cdot 22 = 440\,\text{Hz}
$$

*Verificación.*
Por otro camino, en un circuito resonante de segundo orden $f_0 = \sqrt{f_1f_2} = \sqrt{432 \cdot 454} = 442.863\,\text{Hz}$, y la media aritmética, 443 Hz, casi coincide con ella porque $Q$ es alto; con esa $f_0$, $Q$ sería $442.863/22 = 20.1302$.
La diferencia, 0.65 %, es la incoherencia de los datos que señala la errata; la respuesta usa los datos que el enunciado relaciona, $Q$ y $B$.
