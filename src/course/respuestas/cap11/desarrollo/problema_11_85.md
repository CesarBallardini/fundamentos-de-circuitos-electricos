*Planteo.*
En la figura 11.96, dos fuentes de $120\angle 0^\circ\,\text{V}$ rms a 60 Hz, apiladas con el neutro (a tierra) entre ellas, dejan el hilo superior $A$ en $+120\,\text{V}$ y el inferior $B$ en $-120\,\text{V}$.
La lámpara de 10 Ω va entre $A$ y el neutro, el refrigerador de 10 Ω en serie con 15 mH entre el neutro y $B$, y la estufa de 30 Ω entre $A$ y $B$.
Se piden $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_n$, con el sentido de las flechas (de las fuentes hacia las cargas, en los tres hilos), la potencia compleja total y el factor de potencia.

*Ecuaciones.*
A 60 Hz, $j\omega L = j5.65487\,\Omega$, y el refrigerador vale $\mathbf{Z}_r = 10 + j5.65487 = 11.4881\angle 29.4876^\circ\,\Omega$.
Cada carga tiene su tensión fija: 120 V la lámpara y el refrigerador, 240 V la estufa.

$$
\mathbf{I}_{lamp} = \frac{120}{10},
\qquad
\mathbf{I}_r = \frac{120}{\mathbf{Z}_r},
\qquad
\mathbf{I}_{est} = \frac{240}{30},
\qquad
\mathbf{I}_1 = \mathbf{I}_{lamp} + \mathbf{I}_{est},
\qquad
\mathbf{I}_2 = -(\mathbf{I}_r + \mathbf{I}_{est})
$$

El signo de $\mathbf{I}_2$ se debe a que las corrientes del refrigerador y de la estufa llegan a $B$ y vuelven a la fuente por el hilo inferior, contra la flecha; la LCK da $\mathbf{I}_n = -(\mathbf{I}_1 + \mathbf{I}_2)$.

*Solución.*
$\mathbf{I}_{lamp} = 12\,\text{A}$, $\mathbf{I}_{est} = 8\,\text{A}$ e $\mathbf{I}_r = 10.4455\angle -29.4876^\circ = 9.09246 - j5.14166\,\text{A}$.

a)

$$
\mathbf{I}_1 = 20\angle 0^\circ\,\text{A},
\qquad
\mathbf{I}_2 = -17.0925 + j5.14166 = 17.8491\angle 163.258^\circ\,\text{A},
\qquad
\mathbf{I}_n = -2.90754 - j5.14166 = 5.90682\angle -119.488^\circ\,\text{A}
$$

b) La fuente superior entrega $120 \cdot 20 = 2400\,\text{VA}$, y la inferior, cuya corriente sale por su $+$ hacia el neutro, $120(-\mathbf{I}_2)^* = 2051.09 + j617\,\text{VA}$:

$$
\mathbf{S} = 4451.09 + j617 = 4493.65\angle 7.89191^\circ\,\text{VA}
$$

c) $\text{fp} = 4451.09/4493.65 = 0.990529$, atrasado.

*Verificación.*
Conservación de la potencia compleja por cargas: la lámpara absorbe $120^2/10 = 1440\,\text{W}$, la estufa $240^2/30 = 1920\,\text{W}$ y el refrigerador $10.4455^2(10 + j5.65487) = 1091.09 + j617\,\text{VA}$; la suma es $4451.09 + j617\,\text{VA}$.
Si las dos cargas de 120 V fueran iguales, $\mathbf{I}_n$ sería nula; la diferencia entre la lámpara y el refrigerador es lo que circula por el neutro.
La netlist de la caja simula el sistema y da las mismas corrientes y la misma potencia.
