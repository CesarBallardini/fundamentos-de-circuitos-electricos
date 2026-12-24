*Planteo.*
En la figura 9.69, entre los terminales de entrada hay un solo camino en serie: el resistor de 50 Ω, cuya tensión es $v$ (con el $+$ del lado del terminal de arriba), el inductor de 2 mH, la fuente dependiente $2v$ (con el $+$ arriba) y el capacitor de 1 µF.
Se pide la impedancia de entrada a 10 krad/s.

*Ecuaciones.*
Con una fuente dependiente no alcanza con combinar impedancias: se aplica una corriente de prueba $\mathbf{I}$ que entra por el terminal de arriba y se calcula la tensión $\mathbf{V}$ que aparece entre los terminales.
A $\omega = 10^4\,\text{rad/s}$, $j\omega L = j20\,\Omega$ y $1/(j\omega C) = -j100\,\Omega$.
La corriente recorre el resistor en el sentido de su $+$ a su $-$, así que $\mathbf{V}_v = 50\,\mathbf{I}$; entra a la fuente dependiente por su $+$, y la LTK da

$$
\mathbf{V} = 50\,\mathbf{I} + j20\,\mathbf{I} + 2\,\mathbf{V}_v - j100\,\mathbf{I}
$$

*Solución.*

$$
\mathbf{V} = \mathbf{I}(50 + j20 + 100 - j100) = \mathbf{I}(150 - j80)
$$

$$
\mathbf{Z}_{\text{en}} = \frac{\mathbf{V}}{\mathbf{I}} = 150 - j80 = 170\angle -28.0725^\circ\,\Omega
$$

La fuente dependiente se comporta como un resistor de 100 Ω en serie, porque su tensión es proporcional a la corriente que la atraviesa.

*Verificación.*
Con $\mathbf{I} = 1\,\text{A}$: $\mathbf{V}_v = 50\,\text{V}$, la fuente dependiente vale 100 V y la suma de las cuatro caídas es $50 + j20 + 100 - j100 = 150 - j80\,\text{V}$.
La potencia media que absorbe la entrada, $\tfrac{1}{2} \cdot 150 \cdot 1^2 = 75\,\text{W}$, es la del resistor (25 W) más la de la fuente dependiente, $\tfrac{1}{2} \cdot 100 \cdot 1 = 50\,\text{W}$, que absorbe porque la corriente entra por su $+$.
La netlist de la caja modela la fuente dependiente con una fuente E controlada por la tensión del resistor e inyecta 1 A: da la misma impedancia.
