*Planteo.*
En la figura 11.50, la reactancia de $j1\,\Omega$ de la izquierda y el resistor de 3 Ω en serie llegan al nodo $b$, en el que la fuente de $4\angle 0^\circ\,\text{A}$ (flecha hacia arriba) inyecta su corriente y del que baja el resistor de 6 Ω.
De $b$, la reactancia de $-j2\,\Omega$ lleva a la resistencia variable $R$, que baja a la referencia.
Se piden el $R$ que absorbe la máxima potencia y esa potencia; los fasores son de pico y la carga es sólo resistiva.

*Ecuaciones.*
Sin $R$, por la reactancia de $-j2\,\Omega$ no circula corriente y $\mathbf{V}_{Th} = \mathbf{V}_b$.
La fuente ve el resistor de 6 Ω en paralelo con la rama $3 + j1\,\Omega$:

$$
\mathbf{Z}_b = 6 \parallel (3 + j1) = 2.04878 + j0.439024\,\Omega
$$

Con la fuente abierta, $\mathbf{Z}_{Th} = \mathbf{Z}_b - j2$.
Para una carga resistiva, la potencia $P = \tfrac{1}{2}\,|\mathbf{V}_{Th}/(\mathbf{Z}_{Th} + R)|^2 R$ es máxima en $R = |\mathbf{Z}_{Th}|$.

*Solución.*

$$
\mathbf{V}_{Th} = 4\,\mathbf{Z}_b = 8.19512 + j1.7561 = 8.38116\angle 12.0948^\circ\,\text{V}
$$

$$
\mathbf{Z}_{Th} = 2.04878 - j1.56098\,\Omega,
\qquad
R = |\mathbf{Z}_{Th}| = 2.57568\,\Omega
$$

$$
\mathbf{I} = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th} + R} = 1.71717\angle 30.7467^\circ\,\text{A},
\qquad
P_{máx} = \tfrac{1}{2} \cdot 1.71717^2 \cdot 2.57568 = 3.79741\,\text{W}
$$

*Verificación.*
Barrido alrededor del óptimo: con $R$ un 1 % menor la carga absorbe $3.79730\,\text{W}$ y con $R$ un 1 % mayor $3.79730\,\text{W}$, ambos menos que en $R = |\mathbf{Z}_{Th}|$.
Una carga conjugada, que no es resistiva, recibiría más: $|\mathbf{V}_{Th}|^2/(8R_{Th}) = 4.28571\,\text{W}$.
La netlist de la caja calcula $\mathbf{V}_{Th}$ y $\mathbf{Z}_{Th}$ con dos copias del circuito y da los mismos valores.
