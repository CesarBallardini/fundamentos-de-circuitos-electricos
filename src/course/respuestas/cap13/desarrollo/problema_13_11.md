*Planteo.*
En la figura 13.80, la fuente de corriente $i_s$ (flecha hacia arriba) está en paralelo con el resistor de 200 Ω; del nodo superior, la bobina de 800 mH (punto a la izquierda) llega al nodo del que baja la bobina de 1200 mH (punto abajo), con $i_x$ hacia abajo; la mutua es de 600 mH.
De ese nodo, el capacitor de 12 µF y el resistor de 150 Ω llegan a la fuente $v_s$ ($+$ arriba).
El enunciado da «$i_x = 4\cos 600t$ A y $v_x = 110\cos(600t + 30^\circ)$»: se leen como $i_s$ y $v_s$, las fuentes de la figura, porque $i_x$ es la incógnita.
Se pide $i_x$ por mallas.

*Ecuaciones.*
A $\omega = 600\,\text{rad/s}$: $j\omega L_1 = j480\,\Omega$, $j\omega L_2 = j720\,\Omega$, $j\omega M = j360\,\Omega$ y $1/(j\omega C) = -j138.889\,\Omega$; las fuentes son $\mathbf{I}_s = 4\angle 0^\circ\,\text{A}$ y $\mathbf{V}_s = 110\angle 30^\circ = 95.2628 + j55\,\text{V}$ (pico).
Mallas horarias: la de la izquierda lleva $\mathbf{I}_s$; $\mathbf{I}_B$ recorre el resistor de 200 Ω, la bobina de 800 mH y la de 1200 mH; $\mathbf{I}_C$, la bobina de 1200 mH, el capacitor, el resistor de 150 Ω y $v_s$.
$\mathbf{I}_B$ entra por el punto de la bobina de 800 mH; por la de 1200 mH baja $\mathbf{I}_x = \mathbf{I}_B - \mathbf{I}_C$, que sale por su punto (abajo), de modo que la corriente que entra por ese punto es $\mathbf{I}_C - \mathbf{I}_B$.
Las tensiones de las bobinas, en el sentido de $\mathbf{I}_B$, son $j480\,\mathbf{I}_B + j360(\mathbf{I}_C - \mathbf{I}_B)$ y $j720(\mathbf{I}_B - \mathbf{I}_C) - j360\,\mathbf{I}_B$.
Las LTK de las dos mallas quedan

$$
\begin{aligned}
(200 + j480)\,\mathbf{I}_B - j360\,\mathbf{I}_C &= 200 \cdot 4 = 800 \\
-j360\,\mathbf{I}_B + (150 + j720 - j138.889)\,\mathbf{I}_C &= -\mathbf{V}_s
\end{aligned}
$$

*Solución.*

$$
\mathbf{I}_B = 1.2959 - j1.56434\,\text{A},
\qquad
\mathbf{I}_C = 0.858783 - j0.583507\,\text{A}
$$

$$
\mathbf{I}_x = \mathbf{I}_B - \mathbf{I}_C = 0.437113 - j0.980833 = 1.07383\angle -65.9797^\circ\,\text{A},
\qquad
i_x(t) = 1.074\cos(600t - 65.98^\circ)\,\text{A}
$$

*Verificación.*
Balance de potencia (fasores de pico).
La fuente de corriente tiene la tensión del resistor de 200 Ω, $200(4 - \mathbf{I}_B) = 624.799\angle 30.0496^\circ\,\text{V}$, y entrega $1081.64 + j625.736\,\text{VA}$; la fuente $v_s$ recibe $\mathbf{I}_C$ por su $+$ y entrega $-\tfrac{1}{2}\mathbf{V}_s\mathbf{I}_C^* = -24.8586 - j51.4098\,\text{VA}$.
En total, $1056.78\,\text{W}$, que disipan los resistores: $\tfrac{1}{2} \cdot 200 \cdot 3.12399^2 + \tfrac{1}{2} \cdot 150 \cdot 1.03826^2 = 975.934 + 80.8491 = 1056.78\,\text{W}$.
La netlist de la caja simula el circuito, con el punto de la bobina de 1200 mH en el nodo de referencia, y da el mismo fasor.
La respuesta impresa en el apéndice G, $461.9\cos(600t - 80.26^\circ)\,\text{mA}$, no se obtiene con ninguna de 24 combinaciones de signos de los puntos, de las fuentes y de la fase de $v_s$.
