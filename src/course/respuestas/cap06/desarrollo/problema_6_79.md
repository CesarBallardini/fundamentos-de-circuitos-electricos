*Planteo.*
Errata del enunciado: la condición inicial se da como v(0); se toma $y(0)$.
Se pide una computadora analógica que resuelva $y' + 4y = f(t)$ con $y(0) = 1\,\text{V}$.
La respuesta es el circuito del esquema, con $C = 1\,\mu\text{F}$: un integrador con salida $w$ y un inversor con salida $y$; los bornes del mismo nombre están unidos.
Es un diseño posible; hay otros.

*Ecuaciones.*
Se despeja la derivada, $y' = f - 4y$, y se integra una vez.
El integrador recibe $f$ por 1 MΩ (peso 1) y su propia salida $w$ por 250 kΩ (peso $1/(250\,\text{k}\Omega \cdot 1\,\mu\text{F}) = 4$):

$$
w' = -f - 4w
$$

El inversor (1 MΩ y 1 MΩ) da $y = -w$.

*Solución.*
Con $w = -y$:

$$
-y' = -f + 4y
\quad\Rightarrow\quad
y' + 4y = f
$$

que es la ecuación pedida.
El capacitor del integrador se precarga para que $w(0) = -y(0) = -1\,\text{V}$.

*Verificación.*
Con $f = 0$ el circuito da $w = -e^{-4t}$ e $y = e^{-4t}\,\text{V}$, que cumple $y' + 4y = 0$ con $y(0) = 1\,\text{V}$; con $f$ constante, $y$ tiende a $f/4$, donde $y' = 0$.
La prueba de la solución simula el circuito (netlist `problema-6-79.cir`, con $f = 2 + \operatorname{sen}3t$) y compara su salida con la integración numérica de la ecuación.
