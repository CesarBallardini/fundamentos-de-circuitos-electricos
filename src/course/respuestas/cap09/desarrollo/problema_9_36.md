*Planteo.*
En la figura 9.43, la fuente $v_s = 60\cos(200t - 10^\circ)\,\text{V}$ entrega $i$ por el resistor de 2 kΩ hasta un nodo, aquí $b$, del que baja el resistor de 1 kΩ y sale el inductor de 100 mH hacia otro nodo, $c$; de $c$ bajan el capacitor de 10 µF y el segundo resistor de 1 kΩ.
Se pide $i(t)$ en estado estable.

*Ecuaciones.*
Con $\omega = 200\,\text{rad/s}$, el inductor vale $j\omega L = j20\,\Omega$ y el capacitor $1/(j\omega C) = 1/(j0.002) = -j500\,\Omega$.
La impedancia que ve la fuente se reduce desde la derecha:

$$
\mathbf{Z} = 2000 + 1000 \parallel \left[j20 + (-j500 \parallel 1000)\right]
$$

*Solución.*
$-j500 \parallel 1000 = 200 - j400\,\Omega$; con el inductor, $200 - j380\,\Omega$; en paralelo con 1 kΩ, $242.616 - j239.838\,\Omega$; y con los 2 kΩ:

$$
\mathbf{Z} = 2242.62 - j239.838 = 2255.40\angle -6.10434^\circ\,\Omega
$$

$$
\mathbf{I} = \frac{60\angle -10^\circ}{2255.40\angle -6.10434^\circ} = 26.6028\angle -3.89566^\circ\,\text{mA},
\qquad
i(t) = 26.6\cos(200t - 3.896^\circ)\,\text{mA}
$$

*Verificación.*
Balance de potencia media.
Las tensiones de nodo son $\mathbf{V}_b = \mathbf{I}(242.616 - j239.838) = 9.07559\angle -48.5659^\circ\,\text{V}$ y $\mathbf{V}_c = \mathbf{V}_b(200 - j400)/(200 - j380) = 9.45169\angle -49.7593^\circ\,\text{V}$.
Los resistores absorben $\tfrac{1}{2}|\mathbf{I}|^2 \cdot 2000 = 0.707708\,\text{W}$, $|\mathbf{V}_b|^2/2000 = 0.0411832\,\text{W}$ y $|\mathbf{V}_c|^2/2000 = 0.0446672\,\text{W}$, en total $0.793558\,\text{W}$; la fuente entrega $\tfrac{1}{2}\operatorname{Re}\{\mathbf{V}_s\mathbf{I}^*\} = 0.793558\,\text{W}$.
La netlist de la caja simula el circuito a 200 rad/s y da el mismo fasor.
