*Planteo.*
En la figura 13.102, el borne superior llega por el resistor de 10 Ω a la bobina de $j12\,\Omega$ (punto arriba), que baja al borne inferior.
Está acoplada ($j15\,\Omega$) con la bobina de $j40\,\Omega$ (punto abajo), que se cierra con el resistor de 20 Ω y el capacitor de $-j5\,\Omega$.
Se pide la impedancia de entrada del transformador de núcleo de aire.

*Ecuaciones.*
El secundario sólo se une por la mutua; su impedancia propia es $\mathbf{Z}_{22} = j40 + 20 - j5 = 20 + j35\,\Omega$ y refleja $(\omega M)^2/\mathbf{Z}_{22}$, que no depende de los puntos:

$$
\mathbf{Z}_\text{ent} = 10 + j12 + \frac{225}{20 + j35}
$$

*Solución.*

$$
\frac{225}{20 + j35} = \frac{225(20 - j35)}{1625} = 2.76923 - j4.84615\,\Omega
$$

$$
\mathbf{Z}_\text{ent} = 12.7692 + j7.15385 = 14.6366\angle 29.2593^\circ\,\Omega
$$

*Verificación.*
Con el equivalente T (bornes inferiores unidos; los puntos en extremos opuestos dan $-M$): $j12 + j15 = j27\,\Omega$ en el primario, $j40 + j15 = j55\,\Omega$ en el secundario y $-j15\,\Omega$ en la rama común.

$$
\mathbf{Z}_\text{ent} = 10 + j27 + \frac{(-j15)(20 + j50)}{20 + j35} = 10 + j27 + 2.76923 - j19.8462 = 12.7692 + j7.15385\,\Omega
$$

La netlist de la caja simula el circuito con una fuente de prueba y da la misma impedancia.
