*Planteo.*
Errata del enunciado: el capacitor es de 100 mF; quizá sea 100 µF; se resuelve con 100 mF y la nota da el resultado con 100 µF.
El capacitor de 100 mF y el resistor de 12 Ω están en paralelo, con la tensión común $v = 6e^{-2000t}\,\text{V}$; se pide la potencia que absorbe la combinación.
La corriente total $i$ entra por el terminal positivo y se reparte en $i_C$ por el capacitor e $i_R$ por el resistor.

*Ecuaciones.*

$$
i = C\,\frac{dv}{dt} + \frac{v}{R}, \qquad p = v\,i
$$

*Solución.*
Con $dv/dt = -12\,000\,e^{-2000t}\,\text{V/s}$,

$$
i_C = 0.1 \cdot (-12\,000)\,e^{-2000t} = -1200\,e^{-2000t}\,\text{A},
\qquad
i_R = \frac{6}{12}\,e^{-2000t} = 0.5\,e^{-2000t}\,\text{A}
$$

$$
p = 6e^{-2000t}\,(-1200 + 0.5)\,e^{-2000t} = -7197\,e^{-4000t}\,\text{W}
$$

La potencia es negativa: el capacitor, al descargarse, entrega más de lo que el resistor disipa.
Con 100 µF, $i_C = -1.2\,e^{-2000t}\,\text{A}$ y $p = 6\,(-1.2 + 0.5)\,e^{-4000t} = -4.2\,e^{-4000t}\,\text{W}$.

*Verificación.*
Por separado, el resistor absorbe $v^2/R = 36/12 = 3\,e^{-4000t}\,\text{W}$ y el capacitor $dw/dt$ con $w = Cv^2/2 = 1.8\,e^{-4000t}\,\text{J}$, es decir $-7200\,e^{-4000t}\,\text{W}$; la suma es $-7197\,e^{-4000t}\,\text{W}$.
