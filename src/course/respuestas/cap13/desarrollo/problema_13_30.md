*Planteo.*
En la figura 13.99, el borne superior llega por la bobina de $j40\,\Omega$ y el resistor de 25 Ω a la bobina de $j30\,\Omega$ (punto arriba), que baja al borne inferior.
Está acoplada ($j10\,\Omega$) con la bobina de $j20\,\Omega$ (punto arriba), que se cierra con el resistor de 8 Ω y el capacitor de $-j6\,\Omega$.
Se pide la impedancia de entrada a) con la impedancia reflejada y b) con el equivalente T del transformador.

*Ecuaciones.*
a) El secundario tiene $\mathbf{Z}_{22} = j20 + 8 - j6 = 8 + j14\,\Omega$ y refleja $(\omega M)^2/\mathbf{Z}_{22}$:

$$
\mathbf{Z}_\text{ent} = j40 + 25 + j30 + \frac{100}{8 + j14}
$$

b) Con los dos puntos arriba y los bornes inferiores unidos, la T tiene $j30 - j10 = j20\,\Omega$ en el primario, $j20 - j10 = j10\,\Omega$ en el secundario y $+j10\,\Omega$ en la rama común:

$$
\mathbf{Z}_\text{ent} = j40 + 25 + j20 + j10 \parallel (j10 + 8 - j6)
$$

*Solución.*
a) $100/(8 + j14) = 100(8 - j14)/260 = 3.07692 - j5.38462\,\Omega$:

$$
\mathbf{Z}_\text{ent} = 25 + j70 + 3.07692 - j5.38462 = 28.0769 + j64.6154 = 70.4518\angle 66.5139^\circ\,\Omega
$$

b) $j10 \parallel (8 + j4) = j10(8 + j4)/(8 + j14) = 3.07692 + j4.61538\,\Omega$:

$$
\mathbf{Z}_\text{ent} = 25 + j60 + 3.07692 + j4.61538 = 28.0769 + j64.6154\,\Omega
$$

*Verificación.*
Los dos métodos dan la misma impedancia.
Por mallas, con 1 V aplicado: $(25 + j70)\,\mathbf{I}_1 - j10\,\mathbf{I}_2 = 1$ y $-j10\,\mathbf{I}_1 + (8 + j14)\,\mathbf{I}_2 = 0$ (la corriente del secundario sube por su bobina y sale por el punto) dan $\mathbf{I}_1 = 0.00565672 - j0.0130182\,\text{A}$ y $1/\mathbf{I}_1 = 28.0769 + j64.6154\,\Omega$.
La netlist de la caja simula el circuito con una fuente de prueba y da el mismo valor.
