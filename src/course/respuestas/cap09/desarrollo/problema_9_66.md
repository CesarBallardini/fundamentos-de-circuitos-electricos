*Planteo.*
En la figura 9.73, la fuente de $60\angle 90^\circ\,\text{V}$ alimenta dos ramas en paralelo.
En la primera, el resistor de 20 Ω (arriba) y la reactancia de $-j5\,\Omega$ (abajo) se unen en el nodo $a$; en la segunda, la reactancia de $j10\,\Omega$ (arriba) y el resistor de 40 Ω (abajo) se unen en el nodo $b$.
Se piden la impedancia $\mathbf{Z}_T$ que ve la fuente y $\mathbf{V}_{ab}$, con el $+$ en $a$.

*Ecuaciones.*

$$
\mathbf{Z}_T = (20 - j5) \parallel (40 + j10)
$$

Cada rama es un divisor de tensión entre el terminal de arriba de la fuente y la referencia de abajo:

$$
\mathbf{V}_a = \mathbf{V}_s\,\frac{-j5}{20 - j5},
\qquad
\mathbf{V}_b = \mathbf{V}_s\,\frac{40}{40 + j10},
\qquad
\mathbf{V}_{ab} = \mathbf{V}_a - \mathbf{V}_b
$$

*Solución.*

$$
\mathbf{Z}_T = \frac{(20 - j5)(40 + j10)}{60 + j5} = \frac{850}{60 + j5} = 14.0690 - j1.17241 = 14.1177\angle -4.76364^\circ\,\Omega
$$

$$
\mathbf{V}_a = (j60)(0.0588235 - j0.235294) = 14.1176 + j3.52941\,\text{V},
\qquad
\mathbf{V}_b = (j60)(0.941176 - j0.235294) = 14.1176 + j56.4706\,\text{V}
$$

$$
\mathbf{V}_{ab} = -j52.9412 = 52.9412\angle -90^\circ\,\text{V}
$$

Las dos tensiones de nodo tienen la misma parte real, así que su diferencia es imaginaria pura.

*Verificación.*
Por el otro lado de cada rama: $\mathbf{V}_{ab} = (\mathbf{V}_s - \mathbf{V}_{20}) - (\mathbf{V}_s - \mathbf{V}_{j10}) = \mathbf{V}_{j10} - \mathbf{V}_{20}$, con $\mathbf{V}_{j10} = \mathbf{V}_s\,j10/(40 + j10) = -14.1176 + j3.52941\,\text{V}$ y $\mathbf{V}_{20} = \mathbf{V}_s\,20/(20 - j5) = -14.1176 + j56.4706\,\text{V}$; la diferencia es otra vez $-j52.9412\,\text{V}$.
El producto de las ramas, $(20 - j5)(40 + j10) = 850\,\Omega^2$, es real, de modo que el ángulo de $\mathbf{Z}_T$ es el opuesto del de la suma $60 + j5$, $-4.76364^\circ$.
La netlist de la caja simula el circuito a 1 rad/s y da los mismos $\mathbf{Z}_T$ y $\mathbf{V}_{ab}$.
