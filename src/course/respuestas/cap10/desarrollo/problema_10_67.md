*Planteo.*
En la figura 10.110 hay un puente: la fuente de $60\angle 45^\circ\,\text{V}$ ($+$ arriba) está entre el vértice superior $T$ y el inferior $O$.
De $T$ al vértice izquierdo, unido al terminal $a$, va la rama de 13 Ω y $-j5\,\Omega$; de $T$ al vértice derecho, unido a $b$, el resistor de 12 Ω.
Del vértice izquierdo a $O$ va el resistor de 10 Ω, y del derecho a $O$ la rama de 8 Ω y $j6\,\Omega$.
Se piden los equivalentes de Thevenin y de Norton en $a$-$b$.

*Tensión de circuito abierto.*
Cada lado del puente es un divisor de tensión, medido desde $O$:

$$
\mathbf{V}_a = 60\angle 45^\circ\,\frac{10}{23 - j5} = 13.7848 + j21.4429\,\text{V},
\qquad
\mathbf{V}_b = 60\angle 45^\circ\,\frac{8 + j6}{20 + j6} = 12.0662 + j26.0786\,\text{V}
$$

$$
\mathbf{V}_{Th} = \mathbf{V}_a - \mathbf{V}_b = 1.71853 - j4.63567 = 4.94396\angle -69.6593^\circ\,\text{V}
$$

*Impedancia de Thevenin.*
Con la fuente en corto, $T$ y $O$ son un mismo nodo, y entre $a$ y $b$ quedan dos paralelos en serie:

$$
\mathbf{Z}_{Th} = (13 - j5) \parallel 10 + 12 \parallel (8 + j6) = (5.84838 - j0.902527) + (5.3945 + j1.98165) = 11.2429 + j1.07912\,\Omega
$$

*Solución.*
$\mathbf{Z}_N = \mathbf{Z}_{Th} = 11.2945\angle 5.48262^\circ\,\Omega$ y

$$
\mathbf{I}_N = \frac{\mathbf{V}_{Th}}{\mathbf{Z}_{Th}} = 0.112245 - j0.423094 = 0.43773\angle -75.142^\circ\,\text{A}
$$

*Verificación.*
Corriente de cortocircuito directa: con $a$ unido a $b$ (nodo $n$), entre $T$ y $n$ quedan $(13 - j5) \parallel 12$ y entre $n$ y $O$, $10 \parallel (8 + j6)$; el divisor da $\mathbf{V}_n = 13.5102 + j24.0187\,\text{V}$.
Por el corto, de $a$ hacia $b$, pasa lo que llega por la rama de 13 Ω menos lo que baja por los 10 Ω: $(60\angle 45^\circ - \mathbf{V}_n)/(13 - j5) - \mathbf{V}_n/10 = 0.112245 - j0.423094\,\text{A}$, igual a $\mathbf{I}_N$.
La netlist de la caja simula el circuito.
