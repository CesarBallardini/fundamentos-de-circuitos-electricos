*Planteo.*
Una batería de automóvil se carga con una corriente constante de 3 A durante 4 h, y la tensión entre sus terminales crece con el tiempo, $v = 10 + t/2$ V, con $t$ en horas.
Se pide la carga transportada, la energía consumida y el costo, con la electricidad a 9 centavos de dólar el kWh.
No hay circuito: son relaciones entre corriente, tensión, energía y costo.

*Ecuaciones.*

$$
q = I\,t, \qquad W = \int_0^{4\,\text{h}} v(t)\,I\,dt, \qquad \text{costo} = W \cdot \text{tarifa}
$$

*Solución.*
a) Con $t = 4\,\text{h} = 14\,400\,\text{s}$:

$$
q = 3\,\text{A} \cdot 14\,400\,\text{s} = 43\,200\,\text{C}
$$

b) Con el tiempo en horas la integral da watts-hora:

$$
W = 3\left[10t + \frac{t^2}{4}\right]_0^4 = 3\,(40 + 4) = 132\,\text{Wh} = 132 \cdot 3600\,\text{J} = 475.2\,\text{kJ}
$$

c) El costo:

$$
\text{costo} = 0.132\,\text{kWh} \cdot 9\,\tfrac{\text{centavos}}{\text{kWh}} = 1.188\ \text{centavos}
$$

*Verificación.*
Como la tensión crece en línea recta de 10 V a 12 V, su valor medio es 11 V, y con corriente constante $W = \bar v\,q = 11 \cdot 43\,200 = 475\,200\,\text{J}$, el mismo resultado.
