*Planteo.*
En la figura 10.92, la fuente $10\operatorname{sen}(t - 30^\circ)\,\text{V}$ ($+$ arriba) llega al nodo $a$ por el resistor de 1 Ω y el capacitor de $\tfrac{1}{6}\,\text{F}$; de $a$ baja el resistor de 2 Ω.
La fuente de 24 V de continua une $a$ ($-$) con el nodo $b$ ($+$); la fuente $2\cos 3t\,\text{A}$ sube hacia $b$, y de $b$ salen el inductor de 2 H y el resistor de 4 Ω, por el que baja $i_o$.
Se pide $i_o$ por superposición.

*Ecuaciones.*
Hay tres pulsaciones (0, 1 y 3 rad/s); cada fuente se resuelve con las otras anuladas y las respuestas se suman en el tiempo.
Continua: el capacitor es un circuito abierto y el inductor un corto; los 24 V empujan corriente por el lazo de los 4 Ω y los 2 Ω:

$$
i_o' = \frac{24}{2 + 4} = 4\,\text{A}
$$

$\omega = 1\,\text{rad/s}$: la fuente es $10\angle -120^\circ\,\text{V}$, el capacitor $-j6\,\Omega$ y el inductor $j2\,\Omega$; la fuente de 24 V en corto une $a$ con $b$, que ve $2 \parallel (4 + j2) = 1.4 + j0.2\,\Omega$:

$$
\mathbf{I} = \frac{10\angle -120^\circ}{1 - j6 + 1.4 + j0.2},
\qquad
\mathbf{I}_o'' = \mathbf{I}\,\frac{2}{2 + 4 + j2}
$$

$\omega = 3\,\text{rad/s}$: la fuente de corriente es $2\angle 0^\circ\,\text{A}$, el capacitor vale $-j2\,\Omega$ y el inductor $j6\,\Omega$; con la fuente de tensión senoidal en corto, la rama izquierda es $1 - j2\,\Omega$ a la referencia, y los 2 A se reparten entre ella, los 2 Ω y $4 + j6\,\Omega$:

$$
\mathbf{V}_b = 2\,\bigl((1 - j2) \parallel 2 \parallel (4 + j6)\bigr),
\qquad
\mathbf{I}_o''' = \frac{\mathbf{V}_b}{4 + j6}
$$

*Solución.*
$\omega = 1$: $\mathbf{I} = 0.970291 - j1.26357\,\text{A}$ y

$$
\mathbf{I}_o'' = 0.16473 - j0.4761 = 0.503793\angle -70.9144^\circ\,\text{A}
$$

$\omega = 3$: el paralelo vale $1.13483 - j0.41573\,\Omega$, $\mathbf{V}_b = 2.26966 - j0.831461\,\text{V}$ y

$$
\mathbf{I}_o''' = 0.0786517 - j0.325843 = 0.335201\angle -76.4296^\circ\,\text{A}
$$

$$
i_o(t) = 4 + 0.5038\cos(t - 70.91^\circ) + 0.3352\cos(3t - 76.43^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia media por pulsación: a 1 rad/s la fuente de tensión entrega $\tfrac{1}{2}\operatorname{Re}(10\angle -120^\circ\,\mathbf{I}^*) = 3.04569\,\text{W}$, igual a lo que disipan el resistor de 1 Ω, el de 2 Ω y el de 4 Ω; a 3 rad/s la fuente de corriente entrega $\tfrac{1}{2} \cdot 2\operatorname{Re}\mathbf{V}_b = 2.26966\,\text{W}$, igual a la suma de los tres resistores.
Un análisis nodal modificado de cada copia (con la fuente de 24 V como un corto de 0 V) da los mismos fasores, y la netlist de la caja simula una copia del circuito por pulsación y da 4 A y los dos fasores.
