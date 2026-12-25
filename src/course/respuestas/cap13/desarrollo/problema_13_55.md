*Planteo.*
En la figura 13.120, unos bornes de entrada alimentan el primario de un transformador ideal 1:4; su secundario está en serie con un resistor de 20 Ω y el primario de un ideal 1:3, cuyo secundario tiene una carga de 60 Ω.
Se pide la resistencia equivalente $R_{eq}$ vista desde la entrada.

*Ecuaciones.*
Cada resistencia del secundario de un ideal $1:n$ se ve desde su primario dividida por $n^2$ (la figura no tiene puntos; no hacen falta, porque la reflejada no depende de ellos).
Del extremo derecho hacia la entrada:

$$
R_{eq} = \frac{1}{4^2}\left[20 + \frac{60}{3^2}\right]
$$

*Solución.*
$60/9 = 6.66667\,\Omega$; con los 20 Ω, $26.6667\,\Omega$:

$$
R_{eq} = \frac{26.6667}{16} = 1.66667\,\Omega
$$

*Verificación.*
Potencia con una corriente de prueba de 1 A en la entrada: el lado de 20 Ω lleva $1/4 = 0.25\,\text{A}$ y el de 60 Ω, $0.25/3 = 0.0833333\,\text{A}$.
Las resistencias disipan $20 \cdot 0.25^2 + 60 \cdot 0.0833333^2 = 1.25 + 0.416667 = 1.66667\,\text{W}$, que es $R_{eq} \cdot 1^2$.
La netlist de la caja calcula la resistencia con una fuente de prueba de 1 V y da el mismo valor.
