*Planteo.*
Errata del enunciado: la segunda condición inicial se da como $v_o(0) = 0$; se toma $v'_o(0) = 0$.
Se pide una computadora analógica que simule $v'' + 2v' + v = 10\operatorname{sen}2t$, con $v(0) = 2\,\text{V}$ y $v'(0) = 0$.
La respuesta es el circuito del esquema, con $R = 1\,\text{M}\Omega$ y $C = 1\,\mu\text{F}$ salvo indicación ($RC = 1\,\text{s}$): el integrador A, con salida $x$; el integrador B, con salida $v$; y un inversor, con salida $z$; los bornes del mismo nombre están unidos.
Es un diseño posible; hay otros.

*Ecuaciones.*
Se despeja la derivada mayor, $v'' = 10\operatorname{sen}2t - 2v' - v$, y se integra dos veces.
Un integrador inversor con entradas $u_k$ por resistores $R_k$ da $y' = -\sum_k u_k/(R_kC)$; con $C = 1\,\mu\text{F}$, 1 MΩ es peso 1 y 500 kΩ peso 2.
Para el integrador A (entradas $10\operatorname{sen}2t$ por 1 MΩ, $x$ por 500 kΩ y $z$ por 1 MΩ):

$$
x' = -10\operatorname{sen}2t - 2x - z
$$

El integrador B (entrada $x$ por 1 MΩ) da $v' = -x$, y el inversor (1 MΩ y 1 MΩ) da $z = -v$.

*Solución.*
Con $x = -v'$ y $z = -v$, la ecuación del integrador A queda

$$
-v'' = -10\operatorname{sen}2t + 2v' + v
\quad\Rightarrow\quad
v'' + 2v' + v = 10\operatorname{sen}2t
$$

que es la ecuación pedida.
Condiciones iniciales: $x(0) = -v'(0) = 0$, así que el capacitor de A parte descargado; el de B se precarga para que su salida empiece en $v(0) = 2\,\text{V}$.

*Verificación.*
La solución exacta de la ecuación con esas condiciones es

$$
v(t) = (3.6 + 6t)\,e^{-t} - 1.2\operatorname{sen}2t - 1.6\cos 2t\,\text{V}
$$

que vale 2 V y tiene derivada nula en $t = 0$, y da $v(1\,\text{s}) = 3.10632\,\text{V}$, $v(2\,\text{s}) = 4.06522\,\text{V}$ y $v(5\,\text{s}) = 2.22173\,\text{V}$.
La prueba de la solución simula el circuito (netlist `problema-6-78.cir`) y compara su salida en 1, 2, 5 y 10 s con la integración numérica de la ecuación.
