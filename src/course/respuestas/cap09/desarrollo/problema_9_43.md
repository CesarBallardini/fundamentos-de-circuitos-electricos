*Planteo.*
En la figura 9.50, la fuente de $60\angle 0^\circ\,\text{V}$ entrega $\mathbf{I}_o$ por el resistor de 50 Ω hasta un nodo, aquí $b$, del que bajan la reactancia de $j80\,\Omega$ y la rama del resistor de 100 Ω en serie con $-j40\,\Omega$.
Se pide $\mathbf{I}_o$.

*Ecuaciones.*
La fuente ve el resistor de 50 Ω en serie con el paralelo de las dos ramas:

$$
\mathbf{I}_o = \frac{60}{50 + j80 \parallel (100 - j40)}
$$

*Solución.*
$j80 \parallel (100 - j40) = \dfrac{j80(100 - j40)}{100 + j40} = \dfrac{8616.26\angle 68.1986^\circ}{107.703\angle 21.8014^\circ} = 80\angle 46.3972^\circ = 55.1724 + j57.9310\,\Omega$, así que la impedancia total es $105.172 + j57.9310 = 120.072\angle 28.8468^\circ\,\Omega$ y

$$
\mathbf{I}_o = \frac{60}{120.072\angle 28.8468^\circ} = 0.4997\angle -28.85^\circ\,\text{A}
$$

*Verificación.*
La tensión del nodo es $\mathbf{V}_b = \mathbf{I}_o \cdot 80\angle 46.3972^\circ = 39.9761\angle 17.5503^\circ\,\text{V}$; la rama de $j80\,\Omega$ lleva $0.150682 - j0.476441\,\text{A}$ y la otra $0.287013 + j0.235350\,\text{A}$, que suman $\mathbf{I}_o = 0.437694 - j0.241091\,\text{A}$.
Balance de potencia media: la fuente entrega $\tfrac{1}{2} \cdot 60 \cdot 0.437694 = 13.1308\,\text{W}$, y los resistores absorben $\tfrac{1}{2} \cdot 0.499701^2 \cdot 50 + \tfrac{1}{2} \cdot 0.371169^2 \cdot 100 = 13.1308\,\text{W}$.
La netlist de la caja realiza las reactancias a 1 rad/s (80 H y 1/40 F) y da la misma corriente.
