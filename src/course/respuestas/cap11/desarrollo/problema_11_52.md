*Planteo.*
En la figura 11.71, la fuente $\mathbf{V}_s$ entrega la corriente $\mathbf{I}$ a la carga $B$, conectada entre sus bornes, y a la serie de las cargas $A$ y $C$, en paralelo con $B$.
$A$ recibe 2 kW con fp 0.8 atrasado, $B$ recibe 3 kVA con fp 0.4 adelantado, y $C$ es inductiva, con 1 kW y 500 VAR.
Se piden el factor de potencia del conjunto y la corriente $\mathbf{I}$ con $\mathbf{V}_s = 120\angle 45^\circ\,\text{V}$ rms.

*Ecuaciones.*
La potencia compleja se conserva sea cual sea la conexión: la fuente entrega la suma de lo que absorben las tres cargas, y de $\mathbf{S} = \mathbf{V}_s\mathbf{I}^*$ sale la corriente:

$$
\mathbf{S} = \mathbf{S}_A + \mathbf{S}_B + \mathbf{S}_C,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|},
\qquad
\mathbf{I} = \left(\frac{\mathbf{S}}{\mathbf{V}_s}\right)^*
$$

*Solución.*
$\mathbf{S}_A = 2000 + j2000\tan(\cos^{-1}0.8) = 2000 + j1500\,\text{VA}$; $\mathbf{S}_B = 3000(0.4 - j0.916515) = 1200 - j2749.55\,\text{VA}$; $\mathbf{S}_C = 1000 + j500\,\text{VA}$.

$$
\mathbf{S} = 4200 - j749.545 = 4266.36\angle -10.1187^\circ\,\text{VA}
$$

a) $\text{fp} = 4200/4266.36 = 0.984446$, adelantado ($Q < 0$).

b)

$$
\mathbf{I} = \left(\frac{4266.36\angle -10.1187^\circ}{120\angle 45^\circ}\right)^* = 35.553\angle 55.1187^\circ = 20.332 + j29.1655\,\text{A}
$$

*Verificación.*
Por ramas: $B$ toma $(\mathbf{S}_B/\mathbf{V}_s)^* = 25\angle 111.422^\circ\,\text{A}$ y la serie $A$–$C$, $[(\mathbf{S}_A + \mathbf{S}_C)/\mathbf{V}_s]^* = 30.0463\angle 11.3099^\circ\,\text{A}$; la suma es $20.332 + j29.1655\,\text{A}$, la misma $\mathbf{I}$.
Con esa corriente de la serie, las tensiones de $A$ y $C$ son $\mathbf{S}_A/\mathbf{I}_{AC}^* = 83.205\angle 48.1798^\circ\,\text{V}$ y $\mathbf{S}_C/\mathbf{I}_{AC}^* = 37.2104\angle 37.875^\circ\,\text{V}$, que suman $120\angle 45^\circ\,\text{V}$, como pide la LTK.
