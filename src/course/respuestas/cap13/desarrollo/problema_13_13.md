*Planteo.*
En la figura 13.82, la fuente $16\angle 0^\circ\,\text{V}$ ($+$ arriba) alimenta, por el resistor de 4 Ω, la bobina de $j5\,\Omega$ del primario, con el punto abajo.
Está acoplada ($j2\,\Omega$) con la bobina de $j5\,\Omega$ del secundario, con el punto arriba, que se cierra con el resistor de 4 Ω, el capacitor de $-j1\,\Omega$ y la bobina de $j2\,\Omega$.
Se pide la impedancia vista desde la fuente.

*Ecuaciones.*
El secundario no tiene otra conexión con el primario, así que refleja $\omega^2M^2/\mathbf{Z}_{22}$, con $\omega M = 2\,\Omega$ y la impedancia propia del secundario

$$
\mathbf{Z}_{22} = 4 + j5 - j1 + j2 = 4 + j6\,\Omega,
\qquad
\mathbf{Z} = 4 + j5 + \frac{(\omega M)^2}{\mathbf{Z}_{22}}
$$

*Solución.*

$$
\frac{4}{4 + j6} = \frac{4(4 - j6)}{52} = 0.307692 - j0.461538\,\Omega
$$

$$
\mathbf{Z} = 4.30769 + j4.53846 = 6.2573\angle 46.4943^\circ\,\Omega
$$

*Verificación.*
Por mallas: con las mallas horarias, $\mathbf{I}_1$ baja por la bobina del primario y sale por su punto, e $\mathbf{I}_2$ sube por la del secundario y sale por el suyo; las dos salen, así que la mutua suma:

$$
(4 + j5)\,\mathbf{I}_1 + j2\,\mathbf{I}_2 = 16,
\qquad
j2\,\mathbf{I}_1 + (4 + j6)\,\mathbf{I}_2 = 0
$$

da $\mathbf{I}_1 = 1.76031 - j1.85462\,\text{A}$ e $\mathbf{I}_2 = -0.691552 + j0.157171\,\text{A}$, y $16/\mathbf{I}_1 = 4.30769 + j4.53846\,\Omega$.
Balance de potencia (pico): la fuente entrega $\tfrac{1}{2} \cdot 16\,\mathbf{I}_1^* = 14.0825 + j14.8369\,\text{VA}$, y los dos resistores de 4 Ω disipan $2(2.55701^2 + 0.709188^2) = 14.0825\,\text{W}$.
La netlist de la caja simula el circuito con una fuente de prueba y da la misma impedancia.
La respuesta impresa en el apéndice G, $4.308 + j6.538\,\Omega$, tiene cambiado el dígito de las unidades de la parte imaginaria.
