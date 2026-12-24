*Planteo.*
En la figura 9.90, la fuente $\mathbf{V}_s$ alimenta el resistor de 80 Ω, con tensión $\mathbf{V}_1$, en serie con una bobina modelada como $R$ en serie con $L$, con tensión $\mathbf{V}_o$.
Tres voltímetros de ca, que sólo miden módulos, dan a 60 Hz $|\mathbf{V}_s| = 145\,\text{V}$, $|\mathbf{V}_1| = 50\,\text{V}$ y $|\mathbf{V}_o| = 110\,\text{V}$; se piden $R$ y $L$.

*Ecuaciones.*
La corriente es la misma en todo el circuito, y su módulo sale del resistor conocido: $|\mathbf{I}| = 50/80 = 0.625\,\text{A}$.
Con $X = \omega L$, los módulos de las impedancias son las tensiones divididas por esa corriente:

$$
|80 + R + jX| = \frac{145}{0.625} = 232\,\Omega,
\qquad
|R + jX| = \frac{110}{0.625} = 176\,\Omega
$$

es decir,

$$
(80 + R)^2 + X^2 = 232^2,
\qquad
R^2 + X^2 = 176^2
$$

*Solución.*
Restando las dos ecuaciones desaparece $X$:

$$
160R + 6400 = 232^2 - 176^2 = 53\,824 - 30\,976 = 22\,848
\;\Rightarrow\;
R = \frac{22\,848 - 6400}{160} = 102.8\,\Omega
$$

$$
X = \sqrt{176^2 - 102.8^2} = 142.857\,\Omega,
\qquad
L = \frac{X}{2\pi \cdot 60} = \frac{142.857}{376.991} = 378.940\,\text{mH}
$$

*Verificación.*
Con $R = 102.8\,\Omega$ y $X = 142.857\,\Omega$: $|182.8 + j142.857| \cdot 0.625 = 232 \cdot 0.625 = 145\,\text{V}$ y $|102.8 + j142.857| \cdot 0.625 = 176 \cdot 0.625 = 110\,\text{V}$, las lecturas dadas.
Las tres tensiones no suman en módulo ($50 + 110 \ne 145$) porque $\mathbf{V}_o$ está desfasada respecto de $\mathbf{V}_1$, en $\arctan(142.857/102.8) = 54.26^\circ$.
No lleva netlist: la respuesta son los dos componentes de la bobina que dan esas lecturas, no una magnitud que la simulación calcule.
