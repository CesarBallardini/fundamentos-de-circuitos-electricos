*Planteo.*
Desde los terminales de la izquierda se encuentra el resistor de 6 Ω en serie, después el de 2 Ω vertical hacia el conductor inferior y, en paralelo con éste, la rama del segundo resistor de 6 Ω en serie con el último de 2 Ω.
Se reduce desde el extremo derecho.

*Ecuaciones.*

$$
R_\text{eq} = 6 + 2 \parallel (6 + 2)
$$

*Solución.*

$$
R_\text{eq} = 6 + \frac{2 \cdot 8}{2 + 8} = 6 + 1.6 = 7.6\,\Omega
$$

*Verificación.*
Hacia atrás, con 1 A en el último resistor de 2 Ω: la rama de la derecha tiene $(6 + 2) \cdot 1 = 8\,\text{V}$, el resistor vertical de 2 Ω lleva $8/2 = 4\,\text{A}$, y el primero de 6 Ω, $1 + 4 = 5\,\text{A}$.
La tensión de entrada es $8 + 6 \cdot 5 = 38\,\text{V}$, y $R_\text{eq} = 38/5 = 7.6\,\Omega$.
Caso límite: el resultado queda entre $6\,\Omega$ (si el resistor vertical fuera un cortocircuito) y $6 + 2 = 8\,\Omega$ (si la rama de la derecha estuviera abierta).
