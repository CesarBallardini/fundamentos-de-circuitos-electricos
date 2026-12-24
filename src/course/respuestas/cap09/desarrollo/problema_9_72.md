*Planteo.*
En la figura 9.79 se llaman $t$ al nodo de arriba al medio, $u$ a la esquina de arriba a la derecha, y $p$ y $q$ a los extremos izquierdo y derecho del resistor horizontal de 20 Ω.
Las ramas son: $a$–$t$, $j6\,\Omega$; $a$–$p$, $j6\,\Omega$ (diagonal); $t$–$p$, $j6\,\Omega$; $t$–$u$, $-j9\,\Omega$; $t$–$q$, $-j9\,\Omega$; $u$–$q$, $-j9\,\Omega$; $p$–$q$, 20 Ω; $p$–$b$, 20 Ω, y $q$–$b$, 10 Ω.
Se pide $\mathbf{Z}_{ab}$.

*Ecuaciones.*
El nodo $u$ sólo une dos reactancias de $-j9\,\Omega$: están en serie, y su $-j18\,\Omega$ queda en paralelo con la $-j9\,\Omega$ directa de $t$ a $q$, $-j18 \parallel -j9 = -j6\,\Omega$.
Los tres $j6\,\Omega$ forman un triángulo $a$–$t$–$p$ de ramas iguales, que equivale a una estrella de $j6/3 = j2\,\Omega$ por rama, con centro $s$.
Así, de $s$ a $q$ quedan en serie $j2$ y $-j6$, es decir $-j4\,\Omega$, y la red se reduce a $a$–$s$, $j2$; $s$–$p$, $j2$; $s$–$q$, $-j4$; $p$–$q$, 20; $p$–$b$, 20, y $q$–$b$, 10 Ω.
Todavía es un puente; el triángulo $s$–$p$–$q$ pasa a estrella con $\Sigma = j2 - j4 + 20 = 20 - j2\,\Omega$:

$$
\mathbf{Z}_s = \frac{(j2)(-j4)}{\Sigma},
\qquad
\mathbf{Z}_p = \frac{(j2)(20)}{\Sigma},
\qquad
\mathbf{Z}_q = \frac{(-j4)(20)}{\Sigma},
\qquad
\mathbf{Z}_{ab} = j2 + \mathbf{Z}_s + (\mathbf{Z}_p + 20) \parallel (\mathbf{Z}_q + 10)
$$

*Solución.*

$$
\mathbf{Z}_s = 0.396040 + j0.0396040\,\Omega,
\qquad
\mathbf{Z}_p = -0.198020 + j1.98020\,\Omega,
\qquad
\mathbf{Z}_q = 0.396040 - j3.96040\,\Omega
$$

$$
(19.8020 + j1.98020) \parallel (10.3960 - j3.96040) = 7.17153 - j1.44501\,\Omega
$$

$$
\mathbf{Z}_{ab} = j2 + 0.396040 + j0.0396040 + 7.17153 - j1.44501 = 7.56757 + j0.594595 = 7.59089\angle 4.49258^\circ\,\Omega
$$

*Verificación.*
Análisis nodal sobre la red original con 1 A inyectado en $a$ y $b$ como referencia: $\mathbf{V}_a = 7.56757 + j0.594595\,\text{V}$, $\mathbf{V}_t = 8.10811 - j2.64865\,\text{V}$, $\mathbf{V}_u = 7.29730 - j0.783784\,\text{V}$, $\mathbf{V}_p = 7.02703 - j2.16216\,\text{V}$ y $\mathbf{V}_q = 6.48649 + j1.08108\,\text{V}$.
Con esas tensiones, los tres resistores absorben $\tfrac{1}{2}\left(|\mathbf{V}_p - \mathbf{V}_q|^2/20 + |\mathbf{V}_p|^2/20 + |\mathbf{V}_q|^2/10\right) = 3.78378\,\text{W}$, igual a $\tfrac{1}{2}\operatorname{Re}\,\mathbf{Z}_{ab} \cdot 1^2$: las reactancias no absorben potencia media.
La netlist de la caja simula la red a 1 rad/s con la misma fuente de prueba y da la misma impedancia.
