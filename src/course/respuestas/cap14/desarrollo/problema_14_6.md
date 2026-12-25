*Planteo.*
En la figura 14.73, la fuente de corriente $\mathbf{I}_s$ inyecta hacia arriba en el nodo $a$, del que baja el resistor de 1 Ω; de $a$ sale por arriba la bobina de 1 H hacia el nodo $b$, del que bajan la bobina de 1 H (con $\mathbf{V}_o$) y el resistor de 1 Ω, recorrido hacia abajo por $\mathbf{I}_o$.
Se pide $\mathbf{H}(s) = \mathbf{I}_o(s)/\mathbf{I}_s(s)$.

*Ecuaciones.*
Con las bobinas como $s\,\Omega$, el paralelo de $b$ y la impedancia de la rama que sale de $a$ son

$$
\mathbf{Z}_b = s \parallel 1 = \frac{s}{s + 1},
\qquad
\mathbf{Z}_r = s + \mathbf{Z}_b
$$

Dos divisores de corriente: $\mathbf{I}_s$ se reparte entre el resistor de $a$ y la rama $\mathbf{Z}_r$, y la corriente de la rama, entre la bobina y el resistor de $b$:

$$
\mathbf{I}_r = \mathbf{I}_s\,\frac{1}{1 + \mathbf{Z}_r},
\qquad
\mathbf{I}_o = \mathbf{I}_r\,\frac{s}{s + 1}
$$

*Solución.*
Con $1 + \mathbf{Z}_r = \big((s + 1)^2 + s\big)/(s + 1)$:

$$
\mathbf{H}(s) = \frac{s + 1}{(s + 1)^2 + s} \cdot \frac{s}{s + 1} = \frac{s}{s^2 + 3s + 1}
$$

Un cero en el origen y dos polos reales, $s = (-3 \pm \sqrt{5})/2$, es decir $-0.381966$ y $-2.61803$.

*Verificación.*
Casos límite: en cd las bobinas son cortocircuitos y la de $b$ deja sin corriente al resistor de salida, $\mathbf{H}(0) = 0$; a frecuencia muy alta la bobina de arriba es un circuito abierto y $\mathbf{H} \to 0$.
En $s = j1$, con fasores: $\mathbf{Z}_b = j/(1 + j) = 0.5 + j0.5\,\Omega$, $\mathbf{Z}_r = 0.5 + j1.5\,\Omega$, $\mathbf{I}_r = \mathbf{I}_s/(1.5 + j1.5)$ e $\mathbf{I}_o = \mathbf{I}_r\,j/(1 + j) = \mathbf{I}_s/3$; la fórmula da $j/(-1 + j3 + 1) = 1/3$.
La netlist de la caja simula el circuito en cd y da $\mathbf{H}(0) = 0$.
