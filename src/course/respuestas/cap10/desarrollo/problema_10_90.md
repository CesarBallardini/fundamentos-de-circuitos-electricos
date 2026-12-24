*Planteo.*
En la figura 10.132, la fuente $\mathbf{V}_i$ ($+$ arriba) alimenta un puente entre el vértice superior $T$ y el inferior $O$.
El brazo izquierdo tiene $R$ y $C$ en serie de $T$ al vértice $L$, y $R$ en paralelo con $C$ de $L$ a $O$; el derecho, $R_1$ de $T$ al vértice $N$ y $R_2$ de $N$ a $O$.
$\mathbf{V}_o$ se toma entre $L$ ($+$) y $N$ ($-$).
Se pide demostrar que el desfase entre entrada y salida es nulo en $f = 1/(2\pi RC)$ y que la ganancia necesaria allí es $\mathbf{A}_v = 3$.
Errata del enunciado: f = ½π RC; f = 1/(2πRC).

*Ecuaciones.*
Con $\mathbf{Z}_s = R + 1/(j\omega C)$ y $\mathbf{Z}_p = R \parallel 1/(j\omega C) = R/(1 + j\omega RC)$, el brazo izquierdo es un divisor:

$$
\frac{\mathbf{V}_L}{\mathbf{V}_i} = \frac{\mathbf{Z}_p}{\mathbf{Z}_s + \mathbf{Z}_p} = \frac{1}{1 + \mathbf{Z}_s/\mathbf{Z}_p}
$$

*Solución.*
$\mathbf{Z}_s/\mathbf{Z}_p = (1 + j\omega RC)^2/(j\omega RC) = (1 - \omega^2R^2C^2 + j2\omega RC)/(j\omega RC) = 2 + j(\omega RC - 1/\omega RC)$, así que

$$
\frac{\mathbf{V}_L}{\mathbf{V}_i} = \frac{1}{3 + j(\omega RC - 1/\omega RC)}
$$

Es real (desfase nulo) cuando $\omega RC = 1/\omega RC$, es decir, $\omega_0 = 1/RC$:

$$
f_0 = \frac{\omega_0}{2\pi} = \frac{1}{2\pi RC},
\qquad
\frac{\mathbf{V}_L}{\mathbf{V}_i}\bigg|_{f_0} = \frac{1}{3}
$$

La red atenúa a un tercio en esa frecuencia, así que el amplificador que la cierre en lazo necesita $\mathbf{A}_v = 3$ para que la ganancia de lazo sea 1.
El brazo $R_1$-$R_2$ es resistivo: $\mathbf{V}_N = \mathbf{V}_i R_2/(R_1 + R_2)$ está siempre en fase con $\mathbf{V}_i$, y por eso $\mathbf{V}_o = \mathbf{V}_L - \mathbf{V}_N$ también lo está en $f_0$.

*Verificación.*
Casos límite: con $\omega \to 0$ el capacitor en serie se abre y $\mathbf{V}_L \to 0$; con $\omega \to \infty$ el capacitor en paralelo pone $L$ en corto con $O$ y también $\mathbf{V}_L \to 0$; la expresión hallada tiende a 0 en los dos extremos y es máxima, 1/3, en $\omega_0$.
La fórmula impresa, $\tfrac{1}{2}\pi RC$, tiene unidades de segundos y no de hertz.
La netlist de la caja simula el puente con $R = 1\,\text{k}\Omega$ y $C = 1\,\mu\text{F}$ en $\omega_0 = 1000\,\text{rad/s}$ y da $\mathbf{V}_L/\mathbf{V}_i = 1/3$, sin parte imaginaria.
