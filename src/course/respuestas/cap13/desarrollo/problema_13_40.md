*Planteo.*
Una fuente de Thevenin $v_{Th} = 10\cos 2000t\,\text{V}$ con $R_{Th} = 100\,\Omega$ alimenta el primario de un transformador ideal de relación de vueltas 5, con una carga de 200 Ω en el secundario (esquema propio).
Se pide la potencia promedio de la carga.
Se toma $n = N_2/N_1 = 5$, un transformador elevador.

*Ecuaciones.*
La carga reflejada al primario es $R_L/n^2$; la corriente del primario (fasor de pico) y la potencia de la carga son

$$
\mathbf{I}_1 = \frac{10}{100 + 200/n^2},
\qquad
P = \tfrac{1}{2}|\mathbf{I}_1|^2 \frac{200}{n^2}
$$

*Solución.*
$200/25 = 8\,\Omega$, $\mathbf{I}_1 = 10/108 = 0.0925926\,\text{A}$ y

$$
P = \tfrac{1}{2} \cdot 0.0925926^2 \cdot 8 = 0.0342936\,\text{W} = 34.2936\,\text{mW}
$$

*Verificación.*
Del lado del secundario: la tensión del primario es $8 \cdot 0.0925926 = 0.740741\,\text{V}$, la del secundario $5 \cdot 0.740741 = 3.7037\,\text{V}$, y $\tfrac{1}{2} \cdot 3.7037^2/200 = 34.2936\,\text{mW}$.
Con la lectura inversa, $n = 1/5$ (reductor), la reflejada sería 5000 Ω y la potencia, $\tfrac{1}{2}(10/5100)^2 \cdot 5000 = 9.61169\,\text{mW}$.
La netlist de la caja simula el circuito con $n = 5$ y da la misma potencia.
