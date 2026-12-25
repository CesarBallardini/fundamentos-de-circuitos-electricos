*Planteo.*
En la figura 13.142, la fuente $120\angle 0^\circ\,\text{V}$ de $f = 100\,\text{Hz}$ envía $\mathbf{I}_1$ por un resistor de 70 Ω y un capacitor de 50 µF a la bobina de 8 H, que vuelve a la línea inferior (punto arriba).
Del otro lado, las bobinas de 4 H (arriba, punto abajo) y 2 H (abajo, punto arriba) están en serie con los puntos en el nodo $m$ que las une; del borne superior de la de 4 H, $\mathbf{I}_2$ recorre un resistor de 100 Ω y una bobina de 3 H hasta un nodo $u$, unido con $m$ por un resistor de 200 Ω, del que baja un capacitor de 60 µF; por el conductor inferior, $\mathbf{I}_3$ vuelve hacia la izquierda al borne inferior de la de 2 H.
Las mutuas son 2 H (8 H con 4 H) y 1 H (8 H con 2 H).
Errata del enunciado: la figura no da la mutua entre 4 H y 2 H; se toma nula.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$.

*Ecuaciones.*
A $\omega = 2\pi \cdot 100 = 628.319\,\text{rad/s}$: $X_8 = 5026.55$, $X_4 = 2513.27$, $X_2 = 1256.64$, $X_3 = 1884.96\,\Omega$, las mutuas $X_{M,84} = 1256.64$ y $X_{M,82} = 628.319\,\Omega$, y los capacitores $-j31.8310$ y $-j26.5258\,\Omega$.
Se toman tres mallas horarias: $\mathbf{I}_1$ (primario), $\mathbf{I}_2$ (100 Ω, 3 H, 200 Ω y 4 H) e $\mathbf{I}_3$ (200 Ω, 60 µF y 2 H).
$\mathbf{I}_1$ entra por el punto de 8 H e $\mathbf{I}_2$ sube por la de 4 H entrando por su punto (abajo): la mutua 2 H suma; $\mathbf{I}_3$ sube por la de 2 H y sale por su punto: la mutua 1 H resta.

$$
\begin{aligned}
(70 - j31.8310 + j5026.55)\,\mathbf{I}_1 + j1256.64\,\mathbf{I}_2 - j628.319\,\mathbf{I}_3 &= 120 \\
j1256.64\,\mathbf{I}_1 + (300 + j1884.96 + j2513.27)\,\mathbf{I}_2 - 200\,\mathbf{I}_3 &= 0 \\
-j628.319\,\mathbf{I}_1 - 200\,\mathbf{I}_2 + (200 - j26.5258 + j1256.64)\,\mathbf{I}_3 &= 0
\end{aligned}
$$

*Solución.*

$$
\mathbf{I}_1 = 27.6070\angle -87.3734^\circ\,\text{mA},
\qquad
\mathbf{I}_2 = 7.73820\angle 101.022^\circ\,\text{mA},
\qquad
\mathbf{I}_3 = 13.7919\angle -73.0283^\circ\,\text{mA}
$$

*Verificación.*
Balance de potencia: la fuente entrega $120\,\mathbf{I}_1^* = 0.151818 + j3.30936\,\text{VA}$ (en W y var si el fasor es eficaz), y los resistores disipan $70|\mathbf{I}_1|^2 + 100|\mathbf{I}_2|^2 + 200|\mathbf{I}_2 - \mathbf{I}_3|^2 = 0.151818\,\text{W}$.
La reactiva de las bobinas (propias y mutuas, con los signos de arriba) y de los capacitores suma $3.30936\,\text{var}$.
Los coeficientes $k = 2/\sqrt{8 \cdot 4} = 0.353553$ y $1/\sqrt{8 \cdot 2} = 0.25$ son menores que 1; la netlist de la caja simula el circuito a 100 Hz con ellos y da las mismas corrientes.
La respuesta impresa en el apéndice G (104.5∠13.96° mA, 29.54∠−143.8° mA y 208.8∠24.4° mA) no resulta del circuito: con 120 V sobre impedancias de varios kΩ, $I_1$ no puede llegar a 104.5 mA.
