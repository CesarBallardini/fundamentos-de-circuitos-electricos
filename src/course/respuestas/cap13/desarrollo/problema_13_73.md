*Planteo.*
En la figura 13.135, tres terminales con $450\angle 0^\circ$, $450\angle -120^\circ$ y $450\angle 120^\circ\,\text{V}$ (líneas 1, 2 y 3, que entregan $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$) alimentan tres transformadores 3:1.
Cada primario está entre dos líneas (el primero entre 1 y 2, el segundo entre 2 y 3, el tercero entre 3 y 1); los bornes inferiores de los secundarios están unidos, y de los superiores salen $\mathbf{I}_a$, $\mathbf{I}_b$ e $\mathbf{I}_c$ hacia una carga en estrella de $8 - j6\,\Omega$ por fase, con su neutro a tierra.
Errata del enunciado: la figura no tiene puntos; se toma la polaridad que da un sistema equilibrado.
Se piden a) la conexión del transformador, b) $\mathbf{I}_2$ e $\mathbf{I}_c$ y c) la potencia promedio de la carga.

*Ecuaciones.*
Los 450 V se leen como tensiones de fase eficaces de la fuente, respecto de tierra.
Cada primario recibe una tensión de línea, $\mathbf{V}_{12} = 450\sqrt{3}\angle 30^\circ\,\text{V}$ y sus rotaciones, y su secundario da un tercio, con el borne superior como extremo con punto (el que corresponde a la primera línea de cada par).
El neutro de la estrella de los secundarios no está unido al de la carga; con carga equilibrada los dos quedan al mismo potencial.
La corriente de cada primario es la de su secundario dividida por 3, y la de cada línea, la diferencia de las de los dos devanados que llegan a ella:

$$
\mathbf{V}_{an} = \frac{\mathbf{V}_{12}}{3},
\qquad
\mathbf{I}_a = \frac{\mathbf{V}_{an}}{8 - j6},
\qquad
\mathbf{I}_2 = \frac{\mathbf{I}_b - \mathbf{I}_a}{3},
\qquad
P = 3 \cdot 8\,|\mathbf{I}_a|^2
$$

*Solución.*
a) Los primarios forman una delta y los secundarios una estrella: la conexión es Δ-Y.

b) $\mathbf{V}_{an} = 779.423\angle 30^\circ/3 = 259.808\angle 30^\circ\,\text{V}$, y con $8 - j6 = 10\angle -36.8699^\circ\,\Omega$, $\mathbf{I}_a = 25.9808\angle 66.8699^\circ\,\text{A}$; las otras fases van atrasadas 120° y 240°:

$$
\mathbf{I}_c = 25.9808\angle -173.130^\circ\,\text{A},
\qquad
\mathbf{I}_2 = \frac{25.9808\angle -53.1301^\circ - 25.9808\angle 66.8699^\circ}{3} = 15\angle -83.1301^\circ\,\text{A}
$$

c)

$$
P = 3 \cdot 8 \cdot 25.9808^2 = 16\,200\,\text{W}
$$

*Verificación.*
Potencia de la fuente: con $\mathbf{I}_1 = (\mathbf{I}_a - \mathbf{I}_c)/3 = 15\angle 36.8699^\circ\,\text{A}$ e $\mathbf{I}_3 = 15\angle 156.870^\circ\,\text{A}$, $\sum \mathbf{V}_k\mathbf{I}_k^* = 3 \cdot 450 \cdot 15\angle -36.8699^\circ = 16\,200 - j12\,150\,\text{VA}$, la potencia compleja de la carga, $3 \cdot (8 - j6) \cdot 25.9808^2$.
Las corrientes de línea de la fuente valen $\sqrt{3}$ veces las de los primarios, $25.9808/3 = 8.66025\,\text{A}$, como en toda delta equilibrada.
La netlist de la caja simula el banco y da las mismas corrientes y potencia.
La respuesta impresa en el apéndice G (en b), $8.66\angle 156.87^\circ\,\text{A}$ y $5\angle -83.13^\circ\,\text{A}$; en c), 1.8 kW) aplica dos veces la relación 3:1 y no respeta el desfase de 30° de la conexión Δ-Y.
