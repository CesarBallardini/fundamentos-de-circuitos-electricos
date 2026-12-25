*Planteo.*
En la figura 13.123, el borne superior $s$ de la fuente $80\cos 4t\,\text{V}$ alimenta dos resistores de 20 Ω: el de abajo llega al nodo $p$, borne superior del primario de un transformador ideal 1:5 (punto del primario arriba), y el de arriba, al nodo $q$, borne superior del secundario (punto del secundario abajo).
Del nodo $q$ baja el resistor de 100 Ω; los devanados y la fuente van a la línea inferior común.
Se pide la potencia promedio que absorbe cada resistor.

*Ecuaciones.*
El circuito es resistivo, así que la frecuencia no cambia nada; la fuente es $80\angle 0^\circ\,\text{V}$ (pico).
El secundario tiene el $+$ en su punto (abajo) con $5\mathbf{V}_p$, de modo que $\mathbf{V}_q = -5\mathbf{V}_p$.
Si $\mathbf{I}_p$ entra por el punto del primario, la corriente que sale del secundario por su borne superior es $-\mathbf{I}_p/5$ (así $\mathbf{V}_q\,(-\mathbf{I}_p/5)^* = \mathbf{V}_p\mathbf{I}_p^*$).
El resistor de 20 Ω de arriba une los dos lados; las leyes de nodos en $p$ y $q$ son

$$
\mathbf{I}_p = \frac{80 - \mathbf{V}_p}{20},
\qquad
\frac{80 - \mathbf{V}_q}{20} - \frac{\mathbf{I}_p}{5} = \frac{\mathbf{V}_q}{100}
$$

*Solución.*
Con $\mathbf{V}_q = -5\mathbf{V}_p$ y multiplicando por 100: $5\,(80 + 5\mathbf{V}_p) - (80 - \mathbf{V}_p) = -5\mathbf{V}_p$, es decir, $31\mathbf{V}_p = -320$:

$$
\mathbf{V}_p = -10.3226\,\text{V},
\qquad
\mathbf{V}_q = 51.6129\,\text{V}
$$

Las potencias promedio, $\tfrac{1}{2}V^2/R$ con la tensión de pico de cada resistor:

$$
P_{20,\,p} = \frac{90.3226^2}{2 \cdot 20} = 203.954\,\text{W},
\qquad
P_{20,\,q} = \frac{28.3871^2}{2 \cdot 20} = 20.1457\,\text{W},
\qquad
P_{100} = \frac{51.6129^2}{2 \cdot 100} = 13.3195\,\text{W}
$$

*Verificación.*
Balance de potencia: la fuente entrega $\mathbf{I}_p + (80 - \mathbf{V}_q)/20 = 4.51613 + 1.41935 = 5.93548\,\text{A}$ y la potencia $\tfrac{1}{2} \cdot 80 \cdot 5.93548 = 237.419\,\text{W}$, la suma de las tres: $203.954 + 20.1457 + 13.3195 = 237.419\,\text{W}$.
El transformador no absorbe potencia: $\mathbf{V}_p\mathbf{I}_p = -46.6181$ y $\mathbf{V}_q\,(-\mathbf{I}_p/5) = -46.6181$ (sin el $\tfrac{1}{2}$): la potencia pasa del secundario al primario.
La netlist de la caja simula el circuito y da las mismas potencias.
