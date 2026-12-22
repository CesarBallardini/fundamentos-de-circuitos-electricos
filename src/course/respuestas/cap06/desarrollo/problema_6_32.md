*Planteo.*
En la figura 6.64, la fuente de corriente $i_s = 30e^{-2t}\,\text{mA}$ (flecha hacia arriba) recorre el capacitor de 12 µF, con $v_1$ ($+$ a la izquierda), y después el par de 20 µF y 40 µF en paralelo, con $v_2$ ($+$ arriba).
Las tensiones iniciales son $v_1(0) = 50\,\text{V}$ y $v_2(0) = 20\,\text{V}$.
Se piden a) $v_1(t)$ y $v_2(t)$ y b) la energía de cada capacitor en $t = 0.5\,\text{s}$.

*Ecuaciones.*
La corriente $i_s$ entra por el $+$ de $v_1$ y por el $+$ de $v_2$; el par en paralelo equivale a 60 µF:

$$
v_1(t) = 50 + \frac{1}{12\,\mu\text{F}}\int_0^t i_s\,d\tau,
\qquad
v_2(t) = 20 + \frac{1}{60\,\mu\text{F}}\int_0^t i_s\,d\tau
$$

*Solución.*
La carga que pasa es

$$
\int_0^t 30e^{-2\tau}\,d\tau = 15\left(1 - e^{-2t}\right)\,\text{mC}
$$

a)

$$
v_1 = 50 + 1250\left(1 - e^{-2t}\right) = 1300 - 1250e^{-2t}\,\text{V},
\qquad
v_2 = 20 + 250\left(1 - e^{-2t}\right) = 270 - 250e^{-2t}\,\text{V}
$$

b) En $t = 0.5\,\text{s}$, $e^{-1} = 0.367879$: $v_1 = 1300 - 459.849 = 840.151\,\text{V}$ y $v_2 = 270 - 91.970 = 178.030\,\text{V}$.

$$
w_{12} = \tfrac{1}{2} \cdot 12\,\mu\text{F} \cdot 840.151^2 = 4.2351\,\text{J}
$$

$$
w_{20} = \tfrac{1}{2} \cdot 20\,\mu\text{F} \cdot 178.030^2 = 0.31695\,\text{J},
\qquad
w_{40} = \tfrac{1}{2} \cdot 40\,\mu\text{F} \cdot 178.030^2 = 0.63389\,\text{J}
$$

*Verificación.*
Derivando: $12\,\mu\text{F} \cdot 2500e^{-2t} = 30e^{-2t}\,\text{mA}$ y $60\,\mu\text{F} \cdot 500e^{-2t} = 30e^{-2t}\,\text{mA}$, la corriente de la fuente en los dos casos; en $t = 0$ se recuperan 50 V y 20 V.
La netlist de la caja simula el circuito con esas condiciones iniciales y da las mismas tres energías.
