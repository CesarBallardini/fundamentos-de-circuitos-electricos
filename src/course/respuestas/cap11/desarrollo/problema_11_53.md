*Planteo.*
En la figura 11.72, la fuente de $120\angle 30^\circ\,\text{V}$ entrega la corriente $\mathbf{I}$ a la carga $B$, conectada entre sus bornes, y a la serie de las cargas $A$ y $C$, en paralelo con $B$.
$A$ recibe 4 kVA con fp 0.8 adelantado, $B$ recibe 2.4 kVA con fp 0.6 atrasado, y $C$ es inductiva, con 1 kW y 500 VAR.
Se piden $\mathbf{I}$ y el factor de potencia del conjunto.
El enunciado no dice si la tensión es de pico o eficaz: como hace el libro desde la sección 11.4, se toma eficaz; con la tensión de pico, las mismas potencias piden el doble de corriente, $\mathbf{I} = (2\mathbf{S}/\mathbf{V})^*$.

*Ecuaciones.*
La potencia compleja se conserva sea cual sea la conexión:

$$
\mathbf{S} = \mathbf{S}_A + \mathbf{S}_B + \mathbf{S}_C,
\qquad
\mathbf{I} = \left(\frac{\mathbf{S}}{\mathbf{V}}\right)^*,
\qquad
\text{fp} = \frac{P}{|\mathbf{S}|}
$$

*Solución.*
$\mathbf{S}_A = 4000(0.8 - j0.6) = 3200 - j2400\,\text{VA}$; $\mathbf{S}_B = 2400(0.6 + j0.8) = 1440 + j1920\,\text{VA}$; $\mathbf{S}_C = 1000 + j500\,\text{VA}$.

$$
\mathbf{S} = 5640 + j20 = 5640.04\angle 0.203176^\circ\,\text{VA}
$$

a)

$$
\mathbf{I} = \left(\frac{5640.04\angle 0.203176^\circ}{120\angle 30^\circ}\right)^* = 47.0003\angle 29.7968^\circ = 40.7865 + j23.3557\,\text{A}\ \text{rms}
$$

Con la tensión de pico: $\mathbf{I} = 94.0006\angle 29.7968^\circ\,\text{A}$ de pico.

b) $\text{fp} = 5640/5640.04 = 0.999994$, apenas atrasado ($Q = 20\,\text{VAR} > 0$).

*Verificación.*
Por ramas: $B$ toma $(\mathbf{S}_B/\mathbf{V})^* = 20\angle -23.1301^\circ\,\text{A}$ y la serie $A$–$C$, $[(\mathbf{S}_A + \mathbf{S}_C)/\mathbf{V}]^* = 38.4148\angle 54.3411^\circ\,\text{A}$; la suma es $40.7865 + j23.3557\,\text{A}$.
Las tensiones de $A$ y $C$ con esa corriente son $104.127\angle 17.4712^\circ\,\text{V}$ y $29.1043\angle 80.9061^\circ\,\text{V}$, que suman $120\angle 30^\circ\,\text{V}$.
La corriente queda casi en fase con la tensión ($29.80^\circ$ frente a $30^\circ$), como corresponde a un fp casi unitario.
El apéndice G imprime $\mathbf{I} = 93.97\angle 29.8^\circ\,\text{A}$, la lectura con la tensión de pico.
