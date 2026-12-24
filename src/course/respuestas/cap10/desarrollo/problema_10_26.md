*Planteo.*
En la figura 10.74, la fuente $10\cos 10^3 t\,\text{V}$ ($+$ arriba) llega al nodo $A$ por el resistor de 2 kΩ; de $A$ baja el inductor de 0.4 H, con $i_o$ hacia abajo, y sale el capacitor de 1 µF hasta la fuente $20\operatorname{sen} 10^3 t\,\text{V}$ de la derecha ($+$ arriba).
Se pide $i_o$ con el análisis de lazos.

*Ecuaciones.*
Con $\omega = 10^3\,\text{rad/s}$ y referencia coseno, las fuentes son $10\angle 0^\circ\,\text{V}$ y $20\angle -90^\circ = -j20\,\text{V}$; el inductor vale $j400\,\Omega$ y el capacitor $1/(j10^3 \cdot 10^{-6}) = -j1000\,\Omega$.
Con $\mathbf{I}_1$ (izquierda) e $\mathbf{I}_2$ (derecha) en sentido horario, el inductor lleva $\mathbf{I}_o = \mathbf{I}_1 - \mathbf{I}_2$; el lazo 2 entra por el $+$ de la fuente de la derecha:

$$
(2000 + j400)\,\mathbf{I}_1 - j400\,\mathbf{I}_2 = 10,
\qquad
-j400\,\mathbf{I}_1 + (j400 - j1000)\,\mathbf{I}_2 = -(-j20) = j20
$$

*Solución.*
El determinante vale $(2000 + j400)(-j600) - (-j400)^2 = 400\,000 - j1\,200\,000$, y

$$
\mathbf{I}_1 = 2.5 - j7.5\,\text{mA},
\qquad
\mathbf{I}_2 = -35 + j5\,\text{mA}
$$

$$
\mathbf{I}_o = \mathbf{I}_1 - \mathbf{I}_2 = 37.5 - j12.5 = 39.5285\angle -18.4349^\circ\,\text{mA},
\qquad
i_o(t) = 39.53\cos(1000t - 18.43^\circ)\,\text{mA}
$$

*Verificación.*
La tensión de $A$ por la rama izquierda es $10 - 2000\,\mathbf{I}_1 = 5 + j15\,\text{V}$, y $(5 + j15)/(j400) = 37.5 - j12.5\,\text{mA}$, la misma corriente del inductor.
Balance de potencia compleja: la fuente de la izquierda entrega $\tfrac{1}{2} \cdot 10\,\mathbf{I}_1^* = 0.0125 + j0.0375\,\text{VA}$ y la de la derecha, recorrida por $\mathbf{I}_2$ de $+$ a $-$, $-\tfrac{1}{2}(-j20)\,\mathbf{I}_2^* = 0.05 - j0.35\,\text{VA}$; en total, $0.0625 - j0.3125\,\text{VA}$.
El resistor disipa $\tfrac{1}{2} \cdot 2000 \cdot 0.00790569^2 = 0.0625\,\text{W}$, el inductor absorbe $j0.3125$ y el capacitor $-j0.625\,\text{var}$.
La netlist de la caja simula el circuito a $10^3\,\text{rad/s}$ y da el mismo fasor.
