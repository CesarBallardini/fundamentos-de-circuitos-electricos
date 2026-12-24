*Planteo.*
En la figura 10.93, la fuente $50\cos 2000t\,\text{V}$ está a la izquierda, con el $+$ en el nodo superior $S$ y el $-$ en el nodo $L$; la fuente $2\operatorname{sen} 4000t\,\text{A}$ sube desde la línea inferior hacia $L$.
De $S$ sale el capacitor de 20 µF hasta el nodo superior $T$, y de $L$ el inductor de 40 mH hasta el nodo central $M$; entre $T$ y $M$ está el resistor de 80 Ω, y de $M$ baja el de 60 Ω.
A la derecha, $i_o$ sube por el resistor de 100 Ω desde el $+$ de la fuente de 24 V de continua hasta $T$.
Se pide $i_o$ por superposición.

*Ecuaciones.*
Hay tres pulsaciones (0, 2000 y 4000 rad/s); cada fuente se resuelve con las otras anuladas y las respuestas se suman en el tiempo.
Continua: el capacitor es un circuito abierto, el inductor un corto y la fuente de corriente está abierta; la corriente de la fuente de 24 V recorre 100, 80 y 60 Ω en serie:

$$
i_o' = \frac{24}{100 + 80 + 60} = 0.1\,\text{A} = 100\,\text{mA}
$$

$\omega = 2000\,\text{rad/s}$: el capacitor vale $-j25\,\Omega$, el inductor $j80\,\Omega$, y los 100 Ω van de $T$ a la referencia; con $\mathbf{V}_S = \mathbf{V}_L + 50$, la LCK en el supernodo $S$–$L$, en $T$ y en $M$:

$$
\frac{\mathbf{V}_L + 50 - \mathbf{V}_T}{-j25} + \frac{\mathbf{V}_L - \mathbf{V}_M}{j80} = 0,
\qquad
\frac{\mathbf{V}_L + 50 - \mathbf{V}_T}{-j25} = \frac{\mathbf{V}_T - \mathbf{V}_M}{80} + \frac{\mathbf{V}_T}{100},
\qquad
\frac{\mathbf{V}_L - \mathbf{V}_M}{j80} + \frac{\mathbf{V}_T - \mathbf{V}_M}{80} = \frac{\mathbf{V}_M}{60}
$$

$\omega = 4000\,\text{rad/s}$: el capacitor vale $-j12.5\,\Omega$, el inductor $j160\,\Omega$, la fuente de tensión en corto une $S$ y $L$ en un nodo $X$, y la fuente de corriente, $2\angle -90^\circ\,\text{A}$, entra en $X$; las ecuaciones son las mismas con 50 V reemplazado por 0 y la corriente de la fuente en la LCK de $X$.
En los dos casos, $\mathbf{I}_o = -\mathbf{V}_T/100$.

*Solución.*
$\omega = 2000$:

$$
\mathbf{V}_L = -46.5689 - j26.9759\,\text{V},
\qquad
\mathbf{V}_T = 15.1443 - j15.6176\,\text{V},
\qquad
\mathbf{V}_M = -9.08661 + j9.37056\,\text{V}
$$

$$
\mathbf{I}_o'' = -0.151443 + j0.156176\,\text{A} = 217.546\angle 134.119^\circ\,\text{mA}
$$

$\omega = 4000$:

$$
\mathbf{V}_X = -9.93649 - j122.519\,\text{V},
\qquad
\mathbf{V}_T = 15.1306 - j116.845\,\text{V},
\qquad
\mathbf{V}_M = -9.07833 - j49.8927\,\text{V}
$$

$$
\mathbf{I}_o''' = -0.151306 + j1.16845\,\text{A} = 1178.21\angle 97.3783^\circ\,\text{mA}
$$

$$
i_o(t) = 100 + 217.5\cos(2000t + 134.1^\circ) + 1178\cos(4000t + 97.38^\circ)\,\text{mA}
$$

*Verificación.*
Balance de potencia compleja por pulsación.
A 2000 rad/s, por el capacitor sale del $+$ de la fuente de tensión $(\mathbf{V}_S - \mathbf{V}_T)/(-j25) = 0.45433 - j0.468528\,\text{A}$; la fuente entrega $\tfrac{1}{2} \cdot 50 \cdot (0.45433 + j0.468528) = 11.3583 + j11.7132\,\text{VA}$, y los tres resistores disipan 11.3583 W mientras el inductor y el capacitor absorben en total 11.7132 var.
A 4000 rad/s, la fuente de corriente entrega $\tfrac{1}{2}\mathbf{V}_X(-j2)^* = 122.519 - j9.93649\,\text{VA}$, y los resistores disipan 122.519 W y las reactancias absorben $-9.93649\,\text{var}$.
La netlist de la caja simula una copia del circuito por pulsación y da 0.1 A y los dos fasores.
