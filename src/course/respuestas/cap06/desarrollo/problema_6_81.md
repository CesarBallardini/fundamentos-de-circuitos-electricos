*Planteo.*
Se pide una computadora analógica que simule $v'' + 5v = -2f(t)$.
La respuesta es el circuito del esquema, con $C = 1\,\mu\text{F}$: el integrador A, con salida $x$; el integrador B, con salida $u$; y un inversor, con salida $v$; los bornes del mismo nombre están unidos.
Sin condiciones iniciales dadas, los capacitores parten descargados.
Es un diseño posible; hay otros.

*Ecuaciones.*
Se despeja la derivada mayor, $v'' = -2f - 5v$, y se integra dos veces.
El integrador A recibe $f$ por 500 kΩ (peso 2) y $v$ por 200 kΩ (peso 5); el B recibe $x$ por 1 MΩ (peso 1); el inversor usa 1 MΩ y 1 MΩ:

$$
x' = -2f - 5v,
\qquad
u' = -x,
\qquad
v = -u
$$

*Solución.*
De las dos últimas, $v' = -u' = x$: la salida de A es $v'$.
En la primera:

$$
v'' = -2f - 5v
\quad\Rightarrow\quad
v'' + 5v = -2f(t)
$$

que es la ecuación pedida, con $v(0) = 0$ y $v'(0) = 0$ por los capacitores descargados.

*Verificación.*
Los pesos salen de $R = 1/(\text{peso} \cdot C)$: $1/(2 \cdot 10^{-6}) = 500\,\text{k}\Omega$ y $1/(5 \cdot 10^{-6}) = 200\,\text{k}\Omega$.
Con $f = 0$ y $v(0) \ne 0$, el lazo oscila a $\sqrt{5} = 2.2361\,\text{rad/s}$, la frecuencia propia de $v'' + 5v = 0$; con $f$ constante oscila alrededor de $v = -2f/5$.
La prueba de la solución simula el circuito (netlist `problema-6-81.cir`) y compara su salida con la integración numérica de la ecuación.
