*Planteo.*
En la figura 13.79, la fuente $24\cos 2t\,\text{V}$ ($+$ arriba) está aplicada directamente a la bobina de 2 H del primario, con el punto arriba.
Está acoplada (0.5 H) con la bobina de 2 H del secundario, también con el punto arriba, cargada con el capacitor de 0.5 F, sobre el que está $v_o$ ($+$ arriba).
Se pide $v_o$.

*Ecuaciones.*
A $\omega = 2\,\text{rad/s}$: $j\omega L_1 = j\omega L_2 = j4\,\Omega$, $j\omega M = j1\,\Omega$ y $1/(j\omega C) = -j1\,\Omega$; la fuente es $24\angle 0^\circ\,\text{V}$ (pico).
$\mathbf{I}_1$ baja por el primario y entra por su punto; $\mathbf{I}_2$, horaria en el secundario, sube por su bobina y sale por el punto: la mutua lleva $-j1\,\Omega$.

$$
j4\,\mathbf{I}_1 - j1\,\mathbf{I}_2 = 24,
\qquad
-j1\,\mathbf{I}_1 + (j4 - j1)\,\mathbf{I}_2 = 0
$$

$\mathbf{I}_2$ baja por el capacitor, así que $\mathbf{V}_o = -j1\,\mathbf{I}_2$.

*Solución.*
La segunda ecuación da $\mathbf{I}_2 = \mathbf{I}_1/3$, y la primera, $\mathbf{I}_1(j4 - j/3) = 24$:

$$
\mathbf{I}_1 = \frac{24}{j3.66667} = -j6.54545\,\text{A},
\qquad
\mathbf{I}_2 = -j2.18182\,\text{A}
$$

$$
\mathbf{V}_o = -j1 \cdot (-j2.18182) = -2.18182 = 2.18182\angle 180^\circ\,\text{V},
\qquad
v_o(t) = 2.182\cos(2t + 180^\circ)\,\text{V}
$$

*Verificación.*
Impedancia reflejada: el secundario tiene $\mathbf{Z}_{22} = j4 - j1 = j3\,\Omega$ y refleja $\omega^2M^2/\mathbf{Z}_{22} = 1/(j3) = -j0.333333\,\Omega$; la fuente ve $j3.66667\,\Omega$, la misma de la solución, sin importar los puntos.
Con los puntos, la tensión inducida en el secundario es $j1\,\mathbf{I}_1 = 6.54545\,\text{V}$ con el $+$ en su punto, que impulsa $\mathbf{I}_2$ en sentido horario, y el divisor entre $j4$ y $-j1$ da $\mathbf{V}_o = 6.54545 \cdot (-j1)/(j3) = -2.18182\,\text{V}$: la bobina y el capacitor forman un divisor que invierte el signo.
El circuito no tiene resistores: la fuente entrega sólo potencia reactiva, $\tfrac{1}{2} \cdot 24 \cdot (j6.54545) = j78.5455\,\text{VA}$.
La netlist de la caja simula el circuito y da el mismo fasor.
