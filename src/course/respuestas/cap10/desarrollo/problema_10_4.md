*Planteo.*
En la figura 10.53, la fuente $50\cos 10^3 t\,\text{V}$ ($+$ arriba) entrega $i_1$ por el resistor de 2 kΩ hasta el nodo $A$, del que baja el inductor de 0.5 H; de $A$ sale el capacitor de 2 µF hacia el nodo $B$, donde una fuente de tensión controlada por corriente de $30i_1$ ($+$ arriba) fija la tensión respecto de la línea inferior.
Se pide $i_1$.

*Ecuaciones.*
Con $\omega = 10^3\,\text{rad/s}$, el inductor vale $j10^3 \cdot 0.5 = j500\,\Omega$ y el capacitor $1/(j10^3 \cdot 2 \times 10^{-6}) = -j500\,\Omega$.
La fuente controlada fija $\mathbf{V}_B = 30\mathbf{I}_1$, y la LCK en $A$ es

$$
\mathbf{I}_1 = \frac{50 - \mathbf{V}_A}{2000} = \frac{\mathbf{V}_A}{j500} + \frac{\mathbf{V}_A - 30\mathbf{I}_1}{-j500}
$$

*Solución.*
Las dos admitancias de $A$ se cancelan, $1/(j500) + 1/(-j500) = 0$, y la LCK queda $\mathbf{I}_1 = -30\mathbf{I}_1/(-j500) = -j0.06\,\mathbf{I}_1$, es decir, $(1 + j0.06)\,\mathbf{I}_1 = 0$:

$$
\mathbf{I}_1 = 0,
\qquad
\mathbf{V}_A = 50\,\text{V},
\qquad
i_1(t) = 0
$$

Con $i_1 = 0$ la fuente controlada vale 0 V y actúa como un corto, de modo que el inductor y el capacitor quedan en paralelo entre $A$ y la línea inferior; a $10^3\,\text{rad/s}$ ese paralelo resuena ($\omega^2 LC = 10^6 \cdot 0.5 \cdot 2 \times 10^{-6} = 1$), su impedancia es infinita y no circula corriente por los 2 kΩ.
Errata del enunciado: el paralelo de 0.5 H y 2 µF resuena a 10³ rad/s, y i1 = 0 exactamente; probablemente algún valor es distinto; se da la respuesta del circuito impreso, $i_1 = 0$.

*Verificación.*
Con $\mathbf{V}_A = 50\,\text{V}$ y $\mathbf{V}_B = 0$, por el inductor baja $50/(j500) = -j0.1\,\text{A}$ y por el capacitor pasa de $A$ a $B$ $50/(-j500) = j0.1\,\text{A}$: la suma es cero, que es la corriente que llega por el resistor.
La corriente de $j0.1\,\text{A}$ circula entre el inductor, el capacitor y la fuente controlada sin pasar por la fuente independiente.
La netlist de la caja simula el circuito a $10^3\,\text{rad/s}$ y da $i_1 = 0$.
