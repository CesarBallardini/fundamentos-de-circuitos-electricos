*Planteo.*
En el esquema, un generador trifásico entrega 3.6 kVA con factor de potencia 0.85 en atraso; la carga recibe 2500 W y cada una de las tres líneas $\mathbf{Z}_l$ disipa 80 W.
Se piden las pérdidas en el generador.

*Ecuaciones.*
La potencia activa que sale del generador es $|\mathbf{S}|\,\text{fp}$; por conservación de la potencia, lo que no llega a la carga ni se pierde en las líneas se atribuye a pérdidas del generador, tal como lo plantea el enunciado:

$$
P_g = |\mathbf{S}|\,\text{fp}, \qquad P_\text{gen} = P_g - P_\text{carga} - 3P_\text{línea}
$$

*Solución.*

$$
P_g = 3600 \cdot 0.85 = 3060\,\text{W}, \qquad P_\text{gen} = 3060 - 2500 - 3 \cdot 80 = 320\,\text{W}
$$

*Verificación.*
Balance: $2500 + 240 + 320 = 3060\,\text{W}$, la potencia activa del generador.
La reactiva que entrega, $3600\sqrt{1 - 0.85^2} = 1896.42\,\text{var}$, no interviene en el balance de potencia activa.
