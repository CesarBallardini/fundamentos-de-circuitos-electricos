*Planteo.*
En el esquema, el motor se representa con el resistor de 12 Ω en serie con el reactor de 200 mH entre los terminales $a$ y $b$; la corriente $i = 2te^{-10t}\,\text{A}$ entra por $a$ y $v$ tiene el $+$ en $a$.
Se pide $v(t)$.

*Ecuaciones.*
La LTK suma la caída del resistor y la del reactor, las dos con la convención pasiva:

$$
v = Ri + L\,\frac{di}{dt}
$$

*Solución.*
La derivada de la corriente es

$$
\frac{di}{dt} = 2e^{-10t} - 20te^{-10t} = 2\,(1 - 10t)\,e^{-10t}\,\text{A/s}
$$

y entonces

$$
v = 12 \cdot 2te^{-10t} + 0.2 \cdot 2\,(1 - 10t)\,e^{-10t} = 24te^{-10t} + (0.4 - 4t)\,e^{-10t} = (0.4 + 20t)\,e^{-10t}\,\text{V}
$$

*Verificación.*
En $t = 0$ la corriente es nula y toda la tensión es del reactor: $L\,di/dt = 0.2 \cdot 2 = 0.4\,\text{V}$, el valor de la fórmula.
En $t = 0.1\,\text{s}$ la corriente es máxima ($di/dt = 0$) y toda la tensión es del resistor: $12 \cdot 0.2e^{-1} = 2.4e^{-1} = 0.882911\,\text{V}$, y la fórmula da $(0.4 + 2)\,e^{-1} = 0.882911\,\text{V}$.
