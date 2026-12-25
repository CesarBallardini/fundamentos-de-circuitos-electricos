*Planteo.*
Se pide la mayor frecuencia de corte de un filtro pasaaltas RC armado con un capacitor de 10 pF, otro de 30 pF, un resistor de 1.8 kΩ y otro de 3.3 kΩ.
El esquema propio muestra la disposición que resulta: los capacitores en serie y, a la salida, los resistores en paralelo.

*Ecuaciones.*
El pasaaltas RC de primer orden tiene

$$
f_c = \frac{1}{2\pi RC}
$$

que es máxima con el menor producto $RC$.
Con dos elementos iguales, la menor resistencia es la del paralelo y la menor capacitancia, la de la serie:

$$
R = 1.8\,\text{k}\Omega \parallel 3.3\,\text{k}\Omega = \frac{1.8 \cdot 3.3}{5.1}\,\text{k}\Omega,
\qquad
C = \frac{10 \cdot 30}{10 + 30}\,\text{pF}
$$

*Solución.*

$$
R = 1164.71\,\Omega,
\qquad
C = 7.5\,\text{pF},
\qquad
f_c = \frac{1}{2\pi \cdot 1164.71 \cdot 7.5 \times 10^{-12}} = 18.2198\,\text{MHz}
$$

Si sólo se puede usar un elemento de cada tipo, 1.8 kΩ y 10 pF dan 8.842 MHz.

*Verificación.*
Las dieciséis combinaciones (cada resistor solo, los dos en serie o en paralelo, y lo mismo con los capacitores) dan cortes entre 0.780 MHz (5.1 kΩ con 40 pF) y 18.2198 MHz; la siguiente mayor, 13.6648 MHz, es la del paralelo de resistores con el capacitor de 10 pF solo.
Caso límite: en cd los capacitores son circuitos abiertos y la salida es nula; muy por encima de $f_c$ son cortocircuitos y la salida iguala la entrada.
La netlist de la caja simula el filtro y da el mismo $f_c$.
