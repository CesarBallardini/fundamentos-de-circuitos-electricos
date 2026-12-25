*Planteo.*
En la figura 12.63, una fuente en estrella de secuencia abc con $\mathbf{V}_{an} = 440\angle 0^\circ\,\text{V}$ eficaces se une directamente a una delta desbalanceada: $j10\,\Omega$ entre $A$ y $B$, $20\,\Omega$ entre $B$ y $C$, y $-j5\,\Omega$ entre $C$ y $A$.
Se piden a) las corrientes de línea, b) la potencia real que absorbe la carga y c) la potencia compleja total que entrega la fuente.

*Ecuaciones.*
Sin impedancia de línea, cada rama recibe una tensión de línea de la fuente, $\mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ = 762.102\angle 30^\circ\,\text{V}$, $\mathbf{V}_{bc} = 762.102\angle -90^\circ\,\text{V}$ y $\mathbf{V}_{ca} = 762.102\angle 150^\circ\,\text{V}$.
La ley de Ohm da las corrientes de fase y la LCK en los vértices, las de línea:

$$
\mathbf{I}_{AB} = \frac{\mathbf{V}_{ab}}{j10}, \quad \mathbf{I}_{BC} = \frac{\mathbf{V}_{bc}}{20}, \quad \mathbf{I}_{CA} = \frac{\mathbf{V}_{ca}}{-j5}, \qquad \mathbf{I}_a = \mathbf{I}_{AB} - \mathbf{I}_{CA}, \text{ etc.}
$$

*Solución.*
$\mathbf{I}_{AB} = 76.2102\angle -60^\circ\,\text{A}$, $\mathbf{I}_{BC} = 38.1051\angle -90^\circ\,\text{A}$ e $\mathbf{I}_{CA} = 152.42\angle -120^\circ\,\text{A}$.

a) Las corrientes de línea son

$$
\mathbf{I}_a = 132\angle 30^\circ\,\text{A}, \qquad \mathbf{I}_b = 47.2242\angle 143.794^\circ\,\text{A}, \qquad \mathbf{I}_c = 120.931\angle -129.065^\circ\,\text{A}
$$

b) Sólo el resistor absorbe potencia real: $P = |\mathbf{V}_{bc}|^2/20 = 762.102^2/20 = 29040\,\text{W}$.

c) La fuente entrega

$$
\mathbf{S} = \mathbf{V}_{an}\mathbf{I}_a^* + \mathbf{V}_{bn}\mathbf{I}_b^* + \mathbf{V}_{cn}\mathbf{I}_c^* = 29040 - j58080 = 64935.4\angle -63.4349^\circ\,\text{VA}
$$

*Verificación.*
Las corrientes de línea suman cero, como debe ser sin neutro.
Rama por rama: la bobina absorbe $76.2102^2 \cdot j10 = j58080\,\text{VA}$, el resistor $29040\,\text{W}$ y el capacitor $152.42^2 \cdot (-j5) = -j116160\,\text{VA}$; la suma es la $\mathbf{S}$ de c).
La netlist de la caja simula la fuente y la delta.
