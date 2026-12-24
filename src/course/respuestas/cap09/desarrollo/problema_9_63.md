*Planteo.*
En la figura 9.70, desde el terminal de arriba se pasa por el resistor de 8 Ω y la reactancia de $-j12\,\Omega$ hasta un nodo $a$; el terminal de abajo es la referencia $g$.
Se llaman $b$ al nodo de arriba a la derecha, $m$ y $n$ a los extremos del resistor horizontal de 10 Ω del medio, y $p$ al nodo de abajo a la derecha.
Las ramas son: $a$–$b$, $-j16\,\Omega$; $a$–$m$, 20 Ω; $b$–$n$, 10 Ω; $m$–$n$, 10 Ω; $m$–$g$, $j15\,\Omega$; $n$–$p$, 10 Ω, y $p$–$g$, $-j16\,\Omega$.
Se pide $\mathbf{Z}_T$.

*Ecuaciones.*
El nodo $p$ sólo une dos elementos, así que el resistor de 10 Ω de abajo y la reactancia de $-j16\,\Omega$ de abajo forman una rama serie de $n$ a $g$, de $10 - j16\,\Omega$.
Lo mismo ocurre con $b$: la reactancia de $-j16\,\Omega$ de arriba y el resistor de 10 Ω de la derecha forman una rama de $a$ a $n$, también de $10 - j16\,\Omega$.
Queda un puente entre $a$ y $g$ que no es serie-paralelo; se reemplaza el triángulo $a$–$m$–$n$ ($\mathbf{Z}_{am} = 20$, $\mathbf{Z}_{an} = 10 - j16$, $\mathbf{Z}_{mn} = 10\,\Omega$) por una estrella:

$$
\mathbf{Z}_a = \frac{\mathbf{Z}_{am}\mathbf{Z}_{an}}{\Sigma},
\qquad
\mathbf{Z}_m = \frac{\mathbf{Z}_{am}\mathbf{Z}_{mn}}{\Sigma},
\qquad
\mathbf{Z}_n = \frac{\mathbf{Z}_{an}\mathbf{Z}_{mn}}{\Sigma},
\qquad
\Sigma = \mathbf{Z}_{am} + \mathbf{Z}_{an} + \mathbf{Z}_{mn} = 40 - j16\,\Omega
$$

Entonces $\mathbf{Z}_T = 8 - j12 + \mathbf{Z}_a + (\mathbf{Z}_m + j15) \parallel (\mathbf{Z}_n + 10 - j16)$.

*Solución.*

$$
\mathbf{Z}_a = 7.06897 - j5.17241\,\Omega,
\qquad
\mathbf{Z}_m = 4.31034 + j1.72414\,\Omega,
\qquad
\mathbf{Z}_n = 3.53448 - j2.58621\,\Omega
$$

$$
(4.31034 + j16.7241) \parallel (13.5345 - j18.5862) = 19.6194 + j10.2423\,\Omega
$$

El puente vale, entre $a$ y $g$, $7.06897 - j5.17241 + 19.6194 + j10.2423 = 26.6884 + j5.06990\,\Omega$, y

$$
\mathbf{Z}_T = 8 - j12 + 26.6884 + j5.06990 = 34.6884 - j6.93010 = 35.3738\angle -11.2979^\circ\,\Omega
$$

*Verificación.*
Análisis nodal con 1 A inyectado en $a$ y $g$ como referencia, con las ramas $a$–$b$, $a$–$m$, $b$–$n$, $m$–$n$, $m$–$g$ y $n$–$g$ ($10 - j16\,\Omega$): da $\mathbf{V}_a = 26.6884 + j5.06990\,\text{V}$, $\mathbf{V}_b = 20.4507 + j11.1436\,\text{V}$, $\mathbf{V}_m = 14.2805 + j12.8670\,\text{V}$ y $\mathbf{V}_n = 16.6546 + j7.24512\,\text{V}$.
La tensión de $a$ en volts es la impedancia del puente en ohms, la misma que con la estrella.
La netlist de la caja simula la red completa a 1 rad/s con una fuente de prueba de 1 A en el terminal y da el mismo $\mathbf{Z}_T$.
