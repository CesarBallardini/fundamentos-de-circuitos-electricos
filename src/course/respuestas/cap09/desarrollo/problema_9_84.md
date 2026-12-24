*Planteo.*
En el puente de Maxwell de la figura 9.84, la fuente está entre el vértice de arriba y el de abajo; el medidor une el vértice izquierdo con el derecho.
Arriba a la izquierda está $R_1$ en paralelo con el capacitor patrón $C_s$; arriba a la derecha, $R_3$; abajo a la izquierda, $R_2$; abajo a la derecha, la bobina medida, $R_x$ en serie con $L_x$.
Se pide mostrar que en equilibrio $L_x = R_2R_3C_s$ y $R_x = R_2R_3/R_1$, y calcularlos con $R_1 = 40\,\text{k}\Omega$, $R_2 = 1.6\,\text{k}\Omega$, $R_3 = 4\,\text{k}\Omega$ y $C_s = 0.45\,\mu\text{F}$.

*Ecuaciones.*
En equilibrio los vértices izquierdo y derecho están a la misma tensión, y los productos de los brazos opuestos son iguales:

$$
R_2\,R_3 = \mathbf{Z}_1\,(R_x + j\omega L_x),
\qquad
\frac{1}{\mathbf{Z}_1} = \frac{1}{R_1} + j\omega C_s
$$

de modo que

$$
R_x + j\omega L_x = R_2R_3\left(\frac{1}{R_1} + j\omega C_s\right) = \frac{R_2R_3}{R_1} + j\omega R_2R_3C_s
$$

*Solución.*
Dos complejos son iguales cuando lo son sus partes real e imaginaria:

$$
R_x = \frac{R_2}{R_1}\,R_3,
\qquad
L_x = R_2R_3C_s
$$

que son las expresiones pedidas, independientes de $\omega$.
Con los valores dados:

$$
R_x = \frac{1600 \cdot 4000}{40\,000} = 160\,\Omega,
\qquad
L_x = 1600 \cdot 4000 \cdot 0.45 \times 10^{-6} = 2.88\,\text{H}
$$

*Verificación.*
A una frecuencia cualquiera, por ejemplo $\omega = 1000\,\text{rad/s}$, con 1 V de fuente: $\mathbf{Z}_1 = 1/(25 \times 10^{-6} + j450 \times 10^{-6}) = 123.077 - j2215.38\,\Omega$ y la bobina vale $160 + j2880\,\Omega$.
El vértice izquierdo queda a $R_2/(\mathbf{Z}_1 + R_2) = 0.35 + j0.45\,\text{V}$ y el derecho a $(160 + j2880)/(4000 + 160 + j2880) = 0.35 + j0.45\,\text{V}$, sobre el vértice de abajo: el medidor marca cero.
Unidades: $R_2R_3C_s$ tiene $\Omega^2 \cdot \text{F} = \Omega \cdot \text{s} = \text{H}$.
No lleva netlist: la respuesta son los componentes que equilibran el puente, no una magnitud que la simulación calcule.
