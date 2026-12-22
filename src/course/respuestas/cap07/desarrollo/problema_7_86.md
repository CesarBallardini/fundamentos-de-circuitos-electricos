*Planteo.*
En la figura 7.146, la fuente de 12 V carga el capacitor de 2 µF a través de una resistencia variable de 100 kΩ a 1 MΩ; la unidad de control de la soldadora, en paralelo con el capacitor, mide su tensión.
El pulso de soldadura dura lo que tarda el capacitor en cargarse de 0 a 8 V; se pide el intervalo de duraciones que cubre la resistencia variable.
La unidad de control se toma como una carga despreciable.

*Ecuaciones.*
Respuesta de escalón del RC con el capacitor descargado:

$$
v(t) = 12\left(1 - e^{-t/RC}\right) = 8\,\text{V}
\quad\Rightarrow\quad
e^{-t/RC} = \frac{4}{12}
\quad\Rightarrow\quad
t = RC\ln 3
$$

*Solución.*
Con $\ln 3 = 1.098612$:

$$
t_{min} = 100 \times 10^3 \cdot 2 \times 10^{-6} \cdot 1.098612 = 0.21972\,\text{s}
$$

$$
t_{max} = 10^6 \cdot 2 \times 10^{-6} \cdot 1.098612 = 2.1972\,\text{s}
$$

*Verificación.*
La simulación de la netlist de la caja, con una copia del circuito por cada extremo de la resistencia, da $v = 8\,\text{V}$ en $0.219721\,\text{s}$ y en $2.19722\,\text{s}$.
Como $t$ es proporcional a $R$, el cociente $t_{max}/t_{min} = 10$ es el de las resistencias.
