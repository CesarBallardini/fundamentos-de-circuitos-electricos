*Planteo.*
La fuente de 30 mA inyecta su corriente en el nodo superior y la retira del inferior.
Entre esos dos nodos hay dos columnas, cada una con dos resistores $R$ en serie, y un quinto resistor $R$ une los puntos medios de las columnas.
Se busca el valor de $R$ para el que la fuente entrega 800 mW.

*Ecuaciones.*
Las dos columnas son iguales, así que sus puntos medios quedan a la misma tensión (puente equilibrado) y el resistor central no conduce.
Sin él quedan dos ramas de $2R$ en paralelo, y la potencia que entrega una fuente de corriente sobre una resistencia equivalente es $I^2 R_\text{eq}$:

$$
R_\text{eq} = 2R \parallel 2R = R,
\qquad
p = I^2 R_\text{eq} = I^2 R
$$

*Solución.*

$$
R = \frac{p}{I^2} = \frac{0.8}{0.03^2} = \frac{0.8}{9 \times 10^{-4}} = 888.89\,\Omega
$$

*Verificación.*
Con $R = 888.89\,\Omega$, por cada columna circulan 15 mA y cada uno de sus cuatro resistores absorbe $888.89 \cdot 0.015^2 = 0.2\,\text{W}$: en total 0.8 W.
La tensión de la fuente es $0.03 \cdot 888.89 = 26.667\,\text{V}$, y entrega $26.667 \cdot 0.03 = 0.8\,\text{W}$.
Los puntos medios quedan a $26.667/2 = 13.333\,\text{V}$ los dos, de modo que el resistor central, en efecto, no conduce.
