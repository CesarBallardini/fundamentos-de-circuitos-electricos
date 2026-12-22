*Planteo.*
Una compañía eléctrica cobra un cargo fijo mensual de 6 dólares, 0.02 dólares por cada uno de los primeros 250 kWh y 0.07 dólares por cada kWh adicional.
Se pide la factura de un cliente que consume 1218 kWh en el mes.
No hay circuito: es un cálculo de costo con tarifa escalonada.

*Ecuaciones.*

$$
\text{costo} = 6 + 0.02 \cdot \min(W, 250) + 0.07 \cdot \max(W - 250, 0)
$$

*Solución.*
Por encima de los primeros 250 kWh quedan $1218 - 250 = 968\,\text{kWh}$:

$$
\text{costo} = 6 + 0.02 \cdot 250 + 0.07 \cdot 968 = 6 + 5 + 67.76 = 78.76\ \text{dólares}
$$

*Verificación.*
Otra forma de contar: si todo el consumo se cobrara a 0.07 dólares serían $6 + 0.07 \cdot 1218 = 91.26$ dólares; los primeros 250 kWh cuestan 0.05 dólares menos cada uno, y $91.26 - 0.05 \cdot 250 = 78.76$ dólares.
