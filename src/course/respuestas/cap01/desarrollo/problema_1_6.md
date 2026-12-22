*Planteo.*
La figura 1.23 da la carga que entra a un elemento: sube en línea recta de 0 a 80 mC entre 0 y 2 ms, se mantiene en 80 mC hasta 8 ms y baja en línea recta hasta 0 en 12 ms.
Se pide la corriente en $t = 1$, 6 y 10 ms.
No hay circuito: sólo la relación entre carga y corriente.

*Ecuaciones.*
La corriente es la derivada de la carga; en un tramo recto es su pendiente:

$$
i = \frac{dq}{dt} = \frac{\Delta q}{\Delta t}
$$

*Solución.*
Cada instante cae en el interior de un tramo:

$$
\begin{aligned}
\text{a) } t = 1\,\text{ms}\text{:}\quad & i = \frac{80\,\text{mC} - 0}{2\,\text{ms} - 0} = 40\,\text{A} \\
\text{b) } t = 6\,\text{ms}\text{:}\quad & i = \frac{80\,\text{mC} - 80\,\text{mC}}{8\,\text{ms} - 2\,\text{ms}} = 0 \\
\text{c) } t = 10\,\text{ms}\text{:}\quad & i = \frac{0 - 80\,\text{mC}}{12\,\text{ms} - 8\,\text{ms}} = -20\,\text{A}
\end{aligned}
$$

La corriente negativa de c) indica que la carga sale del elemento en ese tramo.

*Verificación.*
Integrando la corriente por tramos se reconstruye la carga: $40\,\text{A} \cdot 2\,\text{ms} = 80\,\text{mC}$ en el primer tramo, nada en el segundo y $-20\,\text{A} \cdot 4\,\text{ms} = -80\,\text{mC}$ en el tercero.
La suma es nula: a los 12 ms la carga vuelve a 0, como en la figura.
