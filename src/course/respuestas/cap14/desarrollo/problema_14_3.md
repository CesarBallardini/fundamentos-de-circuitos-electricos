*Planteo.*
En la figura 14.70, la fuente $\mathbf{V}_i$ ($+$ arriba) llega por el resistor de 2 Ω al nodo $a$, del que baja el capacitor de 0.1 F; de $a$ sale por arriba el capacitor de 0.2 F hacia el nodo $b$, del que baja el resistor de 5 Ω con $\mathbf{V}_o$ ($+$ arriba).
Se pide $\mathbf{H}(s) = \mathbf{V}_o(s)/\mathbf{V}_i(s)$, con $\mathbf{V}_o = \mathbf{V}_b$.

*Ecuaciones.*
Con las admitancias $0.1s$ y $0.2s$ de los capacitores, las LCK en $b$ y en $a$ son

$$
0.2s(\mathbf{V}_a - \mathbf{V}_b) = \frac{\mathbf{V}_b}{5},
\qquad
\frac{\mathbf{V}_i - \mathbf{V}_a}{2} = 0.1s\,\mathbf{V}_a + 0.2s(\mathbf{V}_a - \mathbf{V}_b)
$$

*Solución.*
La primera da $\mathbf{V}_a = \mathbf{V}_b\,(1 + 1/s) = \mathbf{V}_b\,(s + 1)/s$.
La segunda, ordenada, es $\mathbf{V}_i/2 = (0.5 + 0.3s)\,\mathbf{V}_a - 0.2s\,\mathbf{V}_b$; al reemplazar $\mathbf{V}_a$:

$$
\frac{\mathbf{V}_i}{2} = \mathbf{V}_b\,\frac{(s + 1)(0.5 + 0.3s) - 0.2s^2}{s} = \mathbf{V}_b\,\frac{0.1s^2 + 0.8s + 0.5}{s}
$$

$$
\mathbf{H}(s) = \frac{s}{0.2s^2 + 1.6s + 1} = \frac{5s}{s^2 + 8s + 5}
$$

Un cero en el origen y dos polos reales, $s = -4 \pm \sqrt{11}$, es decir $-0.683375$ y $-7.31662$: un pasabanda.

*Verificación.*
Casos límite: en cd los capacitores son circuitos abiertos y el de 0.2 F aísla la salida, $\mathbf{H}(0) = 0$; a frecuencia muy alta el de 0.1 F cortocircuita el nodo $a$ y $\mathbf{H} \to 0$, como da la fórmula.
En $s = j1$, por impedancias: la rama de 0.2 F y 5 Ω vale $5 - j5\,\Omega$, en paralelo con $-j10\,\Omega$ da $2 - j4\,\Omega$; el divisor con los 2 Ω da $\mathbf{V}_a = (2 - j4)/(4 - j4)\,\mathbf{V}_i$ y $\mathbf{V}_b = \mathbf{V}_a \cdot 5/(5 - j5)$, es decir $\mathbf{H}(j1) = 0.5 + j0.25$, lo mismo que $5j/(-1 + j8 + 5)$.
La netlist de la caja simula el circuito en cd y da $\mathbf{H}(0) = 0$.
