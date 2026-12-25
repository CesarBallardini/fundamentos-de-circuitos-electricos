*Planteo.*
En la figura 11.79, la fuente de corriente de $6\angle 0^\circ\,\text{A}$ rms alimenta dos cargas en paralelo, con la tensión $\mathbf{V}_o$ entre sus bornes: una toma 20 kW con fp 0.8 atrasado y la otra 16 kW con fp 0.9 atrasado.
Se piden $\mathbf{V}_o$ y el factor de potencia que ve la fuente.
Las cargas se dan sólo por su potencia, así que la respuesta sale de la conservación de la potencia compleja.

*Ecuaciones.*

$$
\mathbf{S} = \mathbf{S}_1 + \mathbf{S}_2 = \mathbf{V}_o\mathbf{I}^*,
\qquad
\mathbf{I} = 6\angle 0^\circ\,\text{A}
\quad\Rightarrow\quad
\mathbf{V}_o = \frac{\mathbf{S}}{6}
$$

con $Q_k = P_k\tan(\cos^{-1}\text{fp}_k)$.

*Solución.*
$\tan(\cos^{-1}0.8) = 0.75$ y $\tan(\cos^{-1}0.9) = 0.484322$, así que $\mathbf{S}_1 = 20000 + j15000\,\text{VA}$ y $\mathbf{S}_2 = 16000 + j7749.15\,\text{VA}$:

$$
\mathbf{S} = 36000 + j22749.2 = 42585.5\angle 32.2896^\circ\,\text{VA}
$$

$$
\mathbf{V}_o = \frac{36000 + j22749.2}{6} = 6000 + j3791.53 = 7097.58\angle 32.2896^\circ\,\text{V}\ \text{rms}
$$

$$
\text{fp} = \frac{36000}{42585.5} = 0.845358\ \text{(atrasado)}
$$

*Verificación.*
Con $V_o = 7097.58\,\text{V}$, las cargas equivalen a $\mathbf{Z}_k = V_o^2/\mathbf{S}_k^*$: $\mathbf{Z}_1 = 2015.03\angle 36.8699^\circ\,\Omega$ y $\mathbf{Z}_2 = 2833.63\angle 25.8419^\circ\,\Omega$.
Sus corrientes, $\mathbf{V}_o/\mathbf{Z}_1 + \mathbf{V}_o/\mathbf{Z}_2$, suman exactamente $6\angle 0^\circ\,\text{A}$, la corriente de la fuente.
El fp queda entre los de las dos cargas (0.8 y 0.9), más cerca del de la carga mayor.
