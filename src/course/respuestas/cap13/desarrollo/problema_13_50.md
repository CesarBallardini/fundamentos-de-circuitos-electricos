*Planteo.*
En la figura 13.115, entre los bornes $a$ y $b$ hay un resistor de 8 Ω y una bobina de $j12\,\Omega$ en serie con el primario de un transformador ideal 1:5 (puntos arriba).
Su secundario alimenta, por un resistor de 24 Ω, el primario de un ideal 4:1 (punto abajo en el primario, arriba en el secundario), cuyo secundario tiene en serie 6 Ω y un capacitor de $-j10\,\Omega$.
Se pide la impedancia de entrada $\mathbf{Z}_{ent}$ vista desde $a$-$b$.

*Ecuaciones.*
Una impedancia $\mathbf{Z}$ en el secundario de un ideal $1:n$ se ve desde el primario como $\mathbf{Z}/n^2$, sin que importen los puntos (cambiarlos invierte la tensión y la corriente a la vez).
Se refleja de la derecha hacia la izquierda: el segundo transformador (4:1) tiene $n_2 = 1/4$ y el primero $n_1 = 5$.

$$
\mathbf{Z}_{ent} = 8 + j12 + \frac{1}{n_1^2}\left[24 + \frac{6 - j10}{n_2^2}\right]
$$

*Solución.*
$(6 - j10)/(1/4)^2 = 16\,(6 - j10) = 96 - j160\,\Omega$; con los 24 Ω, $120 - j160\,\Omega$; dividido por $5^2 = 25$, $4.8 - j6.4\,\Omega$:

$$
\mathbf{Z}_{ent} = 8 + j12 + 4.8 - j6.4 = 12.8 + j5.6 = 13.9714\angle 23.6294^\circ\,\Omega
$$

*Verificación.*
Potencia con una corriente de prueba de 1 A (eficaz) entrando por $a$: la corriente del lado de 24 Ω vale $1/5 = 0.2\,\text{A}$ y la del lado de 6 Ω, $0.2/(1/4) = 0.8\,\text{A}$ (en módulo).
La potencia activa es $8 \cdot 1^2 + 24 \cdot 0.2^2 + 6 \cdot 0.8^2 = 8 + 0.96 + 3.84 = 12.8\,\text{W}$ y la reactiva $12 \cdot 1^2 - 10 \cdot 0.8^2 = 5.6\,\text{var}$: $\mathbf{Z}_{ent} = (P + jQ)/I^2 = 12.8 + j5.6\,\Omega$, lo mismo.
La netlist de la caja calcula la impedancia con una fuente de prueba y da el mismo valor.
