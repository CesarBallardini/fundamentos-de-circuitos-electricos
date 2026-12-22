*Planteo.*
Se dispone de capacitores de 10 µF con tensión nominal de 300 V y se necesita un banco de 40 µF para 600 V.
Se pide cuántos capacitores hacen falta y cómo se conectan.

*Ecuaciones.*
En serie, capacitores iguales se reparten la tensión por partes iguales y la capacitancia se divide; en paralelo, la tensión es común y las capacitancias se suman:

$$
C_{rama} = \frac{C}{n_s},
\qquad
C_{banco} = n_p\,C_{rama}
$$

*Solución.*
Para que cada capacitor no pase de 300 V con 600 V en el banco hacen falta $n_s = 2$ en serie: cada rama vale $10/2 = 5\,\mu\text{F}$.
Para llegar a 40 µF:

$$
n_p = \frac{40}{5} = 8\ \text{ramas},
\qquad
2 \cdot 8 = 16\ \text{capacitores}
$$

El banco son 8 ramas en paralelo, cada una con 2 capacitores de 10 µF en serie.

*Verificación.*
Con 600 V, cada rama toma $5\,\mu\text{F} \cdot 600 = 3\,\text{mC}$, y cada capacitor de la rama tiene esa misma carga: $3\,\text{mC}/10\,\mu\text{F} = 300\,\text{V}$, su tensión nominal.
La energía del banco, $\tfrac{1}{2} \cdot 40\,\mu\text{F} \cdot 600^2 = 7.2\,\text{J}$, es la de los 16 capacitores: $16 \cdot \tfrac{1}{2} \cdot 10\,\mu\text{F} \cdot 300^2 = 7.2\,\text{J}$.
