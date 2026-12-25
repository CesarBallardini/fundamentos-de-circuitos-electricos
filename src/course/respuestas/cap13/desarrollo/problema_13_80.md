*Planteo.*
Se pide resolver con un simulador el circuito del problema 13.22 (figura 13.91): la fuente $50\angle 0^\circ\,\text{V}$, el capacitor de $-j50\,\Omega$ con $\mathbf{I}_o$, el resistor de 100 Ω y las tres bobinas de $j40$, $j60$ y $j80\,\Omega$ unidas en el nodo central, con mutuas $j20$, $j10$ y $j30\,\Omega$ y los puntos que describe aquel problema.

*Ecuaciones.*
El simulador necesita inductancias y coeficientes de acoplamiento: a $\omega = 1\,\text{rad/s}$, cada reactancia en ohms es la inductancia en henrios y el capacitor de $-j50\,\Omega$ es de $1/50 = 0.02\,\text{F}$.
Los coeficientes son $k = M/\sqrt{L_1 L_2}$:

$$
k_{40,60} = \frac{20}{\sqrt{2400}} = 0.408248,
\qquad
k_{40,80} = \frac{10}{\sqrt{3200}} = 0.176777,
\qquad
k_{60,80} = \frac{30}{\sqrt{4800}} = 0.433013
$$

Cada bobina se escribe con el borne con punto primero, de modo que el simulador aplica las mutuas con los signos de la figura; un análisis de corriente alterna de un solo punto, a $f = 1/(2\pi)\,\text{Hz}$, da los fasores.

*Solución.*

$$
\mathbf{I}_o = 0.592308 + j1.16154 = 1.30384\angle 62.9814^\circ\,\text{A}
$$

*Verificación.*
Es el resultado del problema 13.22, obtenido allí por nodos con las tres bobinas como ramas y comprobado por mallas.
El conjunto es físicamente posible: los tres coeficientes son menores que 1 y la matriz de inductancias $\begin{bmatrix} 40 & 20 & 10 \\ 20 & 60 & 30 \\ 10 & 30 & 80 \end{bmatrix}\,\text{H}$ tiene autovalores positivos (26.0626, 46.3715 y 107.566 H), es decir, energía almacenada positiva para cualquier juego de corrientes.
Balance de potencia del problema 13.22: el resistor de 100 Ω absorbe la potencia activa que entrega la fuente, $9.42308$ (en W si el fasor es eficaz).
