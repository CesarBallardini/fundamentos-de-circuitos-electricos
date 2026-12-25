*Planteo.*
En la figura 13.110, la fuente $4\operatorname{sen} 30t\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 48 Ω, el primario de un transformador ideal 3:1 (punto arriba).
El secundario (punto abajo) alimenta el capacitor de 1/120 F en serie con el resistor de 8 Ω.
Se pide la potencia promedio del resistor de 8 Ω.

*Ecuaciones.*
A $\omega = 30\,\text{rad/s}$ el capacitor es $1/(j30/120) = -j4\,\Omega$; la fuente es $4\angle -90^\circ\,\text{V}$ (pico).
Con $n = 1/3$, la carga del secundario se refleja multiplicada por $1/n^2 = 9$, sin importar los puntos:

$$
\mathbf{Z}_\text{ent} = 48 + 9(8 - j4) = 120 - j36\,\Omega,
\qquad
P_{8\,\Omega} = \tfrac{1}{2}|\mathbf{I}_1|^2 \cdot 72
$$

porque los 8 Ω del secundario aparecen como 72 Ω en el primario.

*Solución.*

$$
|\mathbf{I}_1| = \frac{4}{|120 - j36|} = \frac{4}{125.284} = 0.0319275\,\text{A}
$$

$$
P_{8\,\Omega} = \tfrac{1}{2} \cdot 0.0319275^2 \cdot 72 = 0.0366972\,\text{W} = 36.6972\,\text{mW}
$$

*Verificación.*
Por Thevenin del lado del secundario: la fuente reflejada vale $n \cdot 4 = 4/3\,\text{V}$ y su resistencia, $48\,n^2 = 5.33333\,\Omega$; con la carga $8 - j4\,\Omega$, $|\mathbf{I}_2| = (4/3)/|13.3333 - j4| = 0.0957826\,\text{A}$ y $\tfrac{1}{2} \cdot 0.0957826^2 \cdot 8 = 36.6972\,\text{mW}$.
Además $|\mathbf{I}_2| = 3|\mathbf{I}_1|$, como exige la relación de vueltas.
Balance: la fuente entrega $\tfrac{1}{2}|\mathbf{I}_1|^2 \cdot 120 = 61.1621\,\text{mW}$, la suma de $24.4648\,\text{mW}$ del resistor de 48 Ω y los $36.6972\,\text{mW}$ de la carga.
La netlist de la caja simula el circuito y da la misma potencia.
