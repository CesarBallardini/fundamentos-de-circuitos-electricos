*Planteo.*
En la figura 10.104, la fuente de $2\angle 0^\circ\,\text{A}$ (flecha hacia arriba) entrega su corriente al nodo superior $A$, del que baja la reactancia de $-j3\,\Omega$ con $\mathbf{I}_x$ hacia abajo.
De $A$ sale el resistor de 4 Ω hasta el terminal $a$, y entre $a$ y $b$ (la referencia) está la fuente controlada $1.5\mathbf{I}_x$, con la flecha hacia $a$.
Se pide el equivalente de Thevenin en $a$-$b$.

*Tensión de circuito abierto.*
Con $a$ abierto, la corriente de la fuente controlada vuelve por los 4 Ω de $a$ hacia $A$, así que por ellos pasa $-1.5\mathbf{I}_x$ de $A$ hacia $a$, y la LCK en $A$ es

$$
2 + 1.5\mathbf{I}_x = \mathbf{I}_x \quad\Rightarrow\quad \mathbf{I}_x = -4\,\text{A}
$$

$\mathbf{V}_A = -j3\,\mathbf{I}_x = j12\,\text{V}$, y

$$
\mathbf{V}_{Th} = \mathbf{V}_A - 4(-1.5\mathbf{I}_x) = j12 - 24 = -24 + j12 = 26.8328\angle 153.435^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente de 2 A abierta y una de prueba de 1 A que entra por $a$, por los 4 Ω pasa $1 + 1.5\mathbf{I}_x$ hacia $A$, y la LCK en $A$ da $1 + 1.5\mathbf{I}_x = \mathbf{I}_x$, $\mathbf{I}_x = -2\,\text{A}$.
$\mathbf{V}_A = -j3(-2) = j6\,\text{V}$ y $\mathbf{V}_a = \mathbf{V}_A + 4(1 + 1.5\mathbf{I}_x) = j6 - 8$:

$$
\mathbf{Z}_{Th} = -8 + j6 = 10\angle 143.13^\circ\,\Omega
$$

*Verificación.*
Corriente de cortocircuito: con $a$ unido a $b$, la LCK en $A$ es $\mathbf{V}_A(1/(-j3) + 1/4) = 2$, de donde $\mathbf{V}_A = 2.88 - j3.84\,\text{V}$ e $\mathbf{I}_x = 1.28 + j0.96\,\text{A}$.
Por el corto pasan la corriente de los 4 Ω y la de la fuente controlada: $\mathbf{V}_A/4 + 1.5\mathbf{I}_x = 2.64 + j0.48\,\text{A}$, igual a $\mathbf{V}_{Th}/\mathbf{Z}_{Th} = (-24 + j12)/(-8 + j6)$.
La parte real negativa de $\mathbf{Z}_{Th}$ se debe a la fuente controlada.
La netlist de la caja simula el circuito abierto y la fuente de prueba.
