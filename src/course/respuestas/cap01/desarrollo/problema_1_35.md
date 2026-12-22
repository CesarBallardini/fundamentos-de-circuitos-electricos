*Planteo.*
La figura 1.33 da la potencia que toma una planta industrial entre las 8:00 y las 8:30, en escalones: 5 MW hasta las 8:05, 4 MW hasta las 8:10, 3 MW hasta las 8:15, 8 MW hasta las 8:20 y 4 MW hasta las 8:30.
Las marcas 8.05, 8.10, … del eje se leen como horas y minutos.
Se pide la energía total consumida, en MWh.
No hay circuito: es un cálculo de energía con una potencia escalonada.

*Ecuaciones.*

$$
W = \sum_k P_k\,\Delta t_k
$$

con intervalos de 5 min $= 1/12\,\text{h}$; el último escalón dura 10 min, es decir dos intervalos.

*Solución.*

$$
W = (5 + 4 + 3 + 8 + 4 + 4) \cdot \frac{1}{12}\,\text{MWh} = \frac{28}{12} = 2.333\,\text{MWh}
$$

*Verificación.*
Escalón por escalón: $5/12 + 4/12 + 3/12 + 8/12 = 20/12 = 1.6667\,\text{MWh}$ en los primeros 20 min, más $4\,\text{MW} \cdot 1/6\,\text{h} = 0.6667\,\text{MWh}$ en los últimos 10 min: 2.333 MWh.
En joules, con los intervalos en segundos: $(5 + 4 + 3 + 8)\,\text{MW} \cdot 300\,\text{s} + 4\,\text{MW} \cdot 600\,\text{s} = 6000 + 2400 = 8400\,\text{MJ}$, y $8400/3600 = 2.333\,\text{MWh}$.
