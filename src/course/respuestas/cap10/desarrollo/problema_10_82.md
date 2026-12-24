*Planteo.*
El circuito es el del problema 10.19 (figura 10.68): la fuente de $12\angle 0^\circ\,\text{V}$ entre el nodo $L$ ($+$) y el nodo central $M$ ($-$); de $L$ bajan el resistor de 2 Ω, con $\mathbf{V}_o$, y sale la reactancia de $j2\,\Omega$ hasta el nodo $R$; de $M$ baja la reactancia de $-j4\,\Omega$ y sale el resistor de 4 Ω hasta $R$; la fuente controlada $0.2\mathbf{V}_o$ inyecta su corriente en $R$.
Se pide $\mathbf{V}_o$ con el simulador.

*Ecuaciones.*
El circuito viene dado con impedancias; para el simulador se elige $\omega = 1\,\text{rad/s}$ ($f = 0.159155\,\text{Hz}$), con lo que $j2\,\Omega$ es un inductor de 2 H y $-j4\,\Omega$ un capacitor de 0.25 F.
La fuente controlada es una fuente de corriente controlada por tensión (elemento G) de transconductancia 0.2 S, que toma la tensión de $L$ y entrega la corriente en $R$.
El simulador resuelve las ecuaciones nodales del problema 10.19: el supernodo $L$-$M$, con $\mathbf{V}_L - \mathbf{V}_M = 12$, y la LCK en $R$.

*Solución.*
El análisis `.ac` de un punto da

$$
\mathbf{V}_o = \mathbf{V}_L = 4.91803 + j5.90164 = 7.68221\angle 50.1944^\circ\,\text{V}
$$

*Verificación.*
El problema 10.19 obtiene el mismo valor a mano: al restar la LCK en $R$ de la del supernodo queda $0.3\mathbf{V}_L + j0.25(\mathbf{V}_L - 12) = 0$, de donde $\mathbf{V}_L = j3/(0.3 + j0.25) = 4.91803 + j5.90164\,\text{V}$.
El resultado no depende de la $\omega$ elegida mientras cada elemento tenga la impedancia dada a esa pulsación.
