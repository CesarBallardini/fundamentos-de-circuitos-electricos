*Planteo.*
Errata del enunciado: un capacitor de 25 mF da τ = 3000 s; quizá sea 25 µF; se resuelve con 25 mF; con 25 µF, τ = 3 s.
En la figura 7.134, la fuente de 4 V ($+$ arriba) y el resistor de 10 kΩ llegan, por la llave que se cierra en $t = 0$, a la entrada inversora del amplificador operacional.
La realimentación, entre esa entrada y la salida $v_o$, son los resistores de 20 kΩ y 100 kΩ en serie, en paralelo con el capacitor de 25 mF; la entrada no inversora va a tierra.
Se pide $v_o(t)$ para $t > 0$, con el capacitor descargado antes de cerrar la llave.

*Ecuaciones.*
La entrada inversora es una tierra virtual; la realimentación es $R_f = 20 + 100 = 120\,\text{k}\Omega$ en paralelo con $C$.
La tensión del capacitor es $0 - v_o$ y no salta: $v_o(0^+) = 0$.
LCK en la entrada inversora:

$$
\frac{4}{10\,\text{k}\Omega} + \frac{v_o}{120\,\text{k}\Omega} + C\,\frac{dv_o}{dt} = 0
$$

En régimen el capacitor es un circuito abierto, y la constante de tiempo es la del paralelo de realimentación:

$$
v_o(\infty) = -\frac{120}{10} \cdot 4,
\qquad
\tau = R_fC = 120 \times 10^3 \cdot 25 \times 10^{-3}
$$

*Solución.*

$$
v_o(\infty) = -48\,\text{V},
\qquad
\tau = 3000\,\text{s}
$$

$$
v_o(t) = -48 + 48e^{-t/3000}\,\text{V}, \quad t > 0
$$

Con 25 µF, el valor final es el mismo y $\tau = 120 \times 10^3 \cdot 25 \times 10^{-6} = 3\,\text{s}$.

*Verificación.*
Sustitución en la LCK, en amperes: $4/10^4 = 4 \times 10^{-4}$; $v_o/(1.2 \times 10^5) = -4 \times 10^{-4} + 4 \times 10^{-4}e^{-t/3000}$; $C\,dv_o/dt = 0.025 \cdot (-48/3000)e^{-t/3000} = -4 \times 10^{-4}e^{-t/3000}$.
La suma es nula para todo $t > 0$.
