*Planteo.*
La figura 1.25 da la corriente que pasa por un punto: sube en línea recta de 0 a 10 mA entre 0 y 1 ms, se mantiene en 10 mA hasta 2 ms y allí cae a cero.
Se pide la carga total que atraviesa el punto.
No hay circuito: sólo la relación entre corriente y carga.

*Ecuaciones.*
La carga es el área bajo la curva de la corriente:

$$
q = \int_0^{2\,\text{ms}} i(t)\,dt
$$

*Solución.*
El área se divide en un triángulo (0 a 1 ms) y un rectángulo (1 a 2 ms):

$$
q = \tfrac{1}{2} \cdot 1\,\text{ms} \cdot 10\,\text{mA} + 1\,\text{ms} \cdot 10\,\text{mA} = 5\,\text{μC} + 10\,\text{μC} = 15\,\text{μC}
$$

*Verificación.*
La figura completa es un trapecio de altura 10 mA con bases paralelas de 2 ms (abajo) y 1 ms (arriba): su área es $\tfrac{1}{2}(2 + 1)\,\text{ms} \cdot 10\,\text{mA} = 15\,\text{μC}$.
Unidades: $\text{mA} \cdot \text{ms} = 10^{-6}\,\text{C} = \text{μC}$.
