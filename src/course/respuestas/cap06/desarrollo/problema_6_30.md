*Planteo.*
En la figura 6.62, la fuente de corriente $i_s$ (flecha hacia arriba) alimenta el capacitor de 6 µF en serie con el de 3 µF; $v_o$ es la tensión del de 3 µF, con el $+$ arriba.
La corriente es un triángulo: sube de 0 a 60 mA entre 0 y 1 s y baja a 0 en 2 s; después es nula.
Los capacitores están descargados en $t = 0$; se pide $v_o(t)$.

*Ecuaciones.*
Los dos capacitores están en serie con la fuente y llevan su corriente, que entra por el $+$ de $v_o$:

$$
v_o(t) = \frac{1}{3\,\mu\text{F}}\int_0^t i_s(\tau)\,d\tau
$$

*Solución.*
Para $0 < t < 1\,\text{s}$, $i_s = 60t\,\text{mA}$ y la carga es $30t^2\,\text{mC}$:

$$
v_o = \frac{30 \times 10^{-3}\,t^2}{3 \times 10^{-6}} = 10^4\,t^2\,\text{V} = 10t^2\,\text{kV}
$$

Para $1 < t < 2\,\text{s}$, $i_s = 60(2 - t)\,\text{mA}$; a los 30 mC del primer tramo se suman $\int_1^t 60(2 - \tau)\,d\tau = 120t - 30t^2 - 90\,\text{mC}$:

$$
v_o = \frac{(120t - 30t^2 - 60) \times 10^{-3}}{3 \times 10^{-6}} = 10\,(4t - t^2 - 2)\,\text{kV}
$$

Para $t > 2\,\text{s}$ la corriente es nula y $v_o$ queda en $10\,(8 - 4 - 2) = 20\,\text{kV}$.

*Verificación.*
Los dos tramos coinciden en $t = 1\,\text{s}$: $10 \cdot 1 = 10(4 - 1 - 2) = 10\,\text{kV}$.
La carga total es el área del triángulo, $\tfrac{1}{2} \cdot 2\,\text{s} \cdot 60\,\text{mA} = 60\,\text{mC}$, y $60\,\text{mC}/3\,\mu\text{F} = 20\,\text{kV}$, el valor final.
