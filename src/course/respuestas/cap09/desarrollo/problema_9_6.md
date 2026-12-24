*Planteo.*
En cada par, las dos senoides tienen la misma frecuencia; se pide cuál se adelanta y en cuántos grados.
Para comparar fases, cada una se escribe como coseno de amplitud positiva, y el desfase se informa en $(-180^\circ, 180^\circ]$.

*Ecuaciones.*
Se usan $\operatorname{sen} x = \cos(x - 90^\circ)$, $-\cos x = \cos(x + 180^\circ)$ y, para una suma de coseno y seno, el fasor $A\cos\omega t + B\operatorname{sen}\omega t \leftrightarrow A - jB$.

*Solución.*
a) $i = 4\operatorname{sen}(4t + 50^\circ) = 4\cos(4t - 40^\circ)$ y $v = 10\cos(4t - 60^\circ)$.
La diferencia es $-40^\circ - (-60^\circ) = 20^\circ$: $i$ se adelanta $20^\circ$ a $v$.

b) $v_2 = -20\cos 377t = 20\cos(377t + 180^\circ)$ y $v_1 = 4\cos(377t + 10^\circ)$.
La diferencia es $180^\circ - 10^\circ = 170^\circ$: $v_2$ se adelanta $170^\circ$ a $v_1$, que es lo mismo que atrasarse $190^\circ$.

c) $x$ tiene el fasor $13 - j5 = 13.9284\angle -21.0375^\circ$, así que

$$
x(t) = 13.93\cos(2t - 21.04^\circ)
$$

y $y = 15\cos(2t - 11.8^\circ)$.
La diferencia es $-11.8^\circ - (-21.0375^\circ) = 9.2375^\circ$: $y$ se adelanta $9.238^\circ$ a $x$.

*Verificación.*
Los cocientes de fasores dan los mismos ángulos: a) $\mathbf{I}/\mathbf{V} = (4\angle -40^\circ)/(10\angle -60^\circ) = 0.4\angle 20^\circ$; b) $\mathbf{V}_2/\mathbf{V}_1 = (-20)/(4\angle 10^\circ) = 5\angle 170^\circ$.
En c), la forma polar de $x$ reproduce la señal original en $t = 0$: $13.9284\cos(-21.0375^\circ) = 13.000$ y la derivada $-2 \cdot 13.9284\operatorname{sen}(-21.0375^\circ) = 10.000$, que son $x(0) = 13$ y $x'(0) = 2 \cdot 5 = 10$.
