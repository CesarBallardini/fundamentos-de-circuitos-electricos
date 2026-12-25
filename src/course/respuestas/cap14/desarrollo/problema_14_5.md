*Planteo.*
En la figura 14.72 a), la fuente $\mathbf{V}_s$ llega por el resistor $R_s$ a dos ramas en paralelo, el resistor $R$ y la bobina $L$; $\mathbf{V}_o$ es la tensión de la bobina.
En la b), la fuente llega por la bobina $L$ a dos ramas en paralelo, el resistor $R$ y el capacitor $C$; $\mathbf{V}_o$ es la tensión del capacitor.
Se pide $\mathbf{H}(s) = \mathbf{V}_o(s)/\mathbf{V}_s(s)$ de cada uno.

*Ecuaciones.*
Cada circuito es un divisor de tensión entre el elemento en serie y el paralelo de la salida, con las impedancias en $s$:

$$
\text{a)}\ \ \mathbf{Z} = R \parallel sL = \frac{sRL}{R + sL},
\qquad
\mathbf{H} = \frac{\mathbf{Z}}{R_s + \mathbf{Z}}
$$

$$
\text{b)}\ \ \mathbf{Z} = R \parallel \frac{1}{sC} = \frac{R}{1 + sRC},
\qquad
\mathbf{H} = \frac{\mathbf{Z}}{sL + \mathbf{Z}}
$$

*Solución.*
a) Al multiplicar por $R + sL$:

$$
\mathbf{H}(s) = \frac{sRL}{R_s(R + sL) + sRL} = \frac{sRL}{RR_s + sL(R + R_s)}
$$

b) Al multiplicar por $1 + sRC$:

$$
\mathbf{H}(s) = \frac{R}{sL(1 + sRC) + R} = \frac{R}{s^2 RLC + sL + R}
$$

*Verificación.*
Casos límite.
En a), en cd la bobina cortocircuita la salida, $\mathbf{H}(0) = 0$; a frecuencia muy alta es un circuito abierto y queda el divisor $R/(R + R_s)$, que es el límite de la fórmula, $sRL/(sL(R + R_s))$: un pasaaltas.
En b), en cd la bobina es un cortocircuito y el capacitor un circuito abierto, $\mathbf{H}(0) = R/R = 1$; a frecuencia muy alta el capacitor cortocircuita la salida y $\mathbf{H} \to 0$: un pasabajas de segundo orden.
Con datos supuestos $R_s = R = 1\,\Omega$, $L = 1\,\text{H}$, $C = 1\,\text{F}$ y $s = j1$: en a) $\mathbf{Z} = 1 \parallel j1 = 0.5 + j0.5\,\Omega$ y el divisor da $(0.5 + j0.5)/(1.5 + j0.5) = 0.4 + j0.2$, igual que $j/(1 + j2)$; en b) $\mathbf{Z} = 0.5 - j0.5\,\Omega$ y el divisor da $(0.5 - j0.5)/(0.5 + j0.5) = -j$, igual que $1/(-1 + j + 1)$.
