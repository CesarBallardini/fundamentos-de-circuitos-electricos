<!-- p. 413 (PDF 441) -->

# Capítulo 10. Análisis senoidal en estado estable

> Tres hombres son mis amigos: el que me estima, el que me detesta y al que le soy indiferente. El que me estima me enseña a apreciar; el que me detesta me enseña a protegerme; al que le soy indiferente me enseña a confiar en mí mismo.
>
> — J. E. Dinger

### Desarrollo de su carrera

#### Carrera en ingeniería de *programación*

La ingeniería de *programación* es el aspecto de la ingeniería que tiene que ver con la aplicación práctica del conocimiento científico en el diseño, elaboración y validación de programas de computación y la documentación asociada necesaria para desarrollarlos, operarlos y mantenerlos. Esta rama de la ingeniería eléctrica está adquiriendo creciente importancia a medida que un mayor número de disciplinas requieren de una u otra forma paquetes de *programas* para ejecutar sus tareas de rutina y a medida que se usan en cada vez más aplicaciones de sistemas microelectrónicos programables.

El papel de un ingeniero de *programación* no debe confundirse con el de un científico en computación; el ingeniero de *programación* es un profesional, no un teórico. Un ingeniero de *programación* debe poseer una amplia habilidad para la programación de computadoras y estar familiarizado con los lenguajes de programación, en particular con C++, que cada vez es más popular. A causa de la estrecha interrelación entre hardware y software, es esencial que un ingeniero de *programación* conozca a fondo el diseño de hardware. Más aún, el ingeniero de *programación* debería poseer ciertos conocimientos especializados del área en la que aplicará su habilidad de desarrollo de software.

![Salida de un programa de modelación: pieza en forma de brazo coloreada por zonas, con una escala de valores a la izquierda.](img/cap10/img-p0441-1.png)

*Salida de un programa de modelación. Por cortesía de Ansoft*

En suma, el campo de la ingeniería de *programación* brinda excelentes posibilidades profesionales a quienes gustan de programar y desarrollar paquetes de software. Las mayores recompensas serán para quienes tengan la mejor preparación, y las oportunidades más interesantes y desafiantes para quienes cuenten con una educación universitaria.

<!-- p. 414 (PDF 442) -->

## 10.1 Introducción

En el capítulo 9 se aprendió que la respuesta forzada o en estado estable de circuitos a entradas senoidales puede obtenerse por medio de fasores. También se aprendió que las leyes de Ohm y de Kirchhoff son aplicables a circuitos de ca. En este capítulo interesa saber cómo se aplican el análisis nodal, el análisis de malla, el teorema de Thevenin, el teorema de Norton, la superposición y las transformaciones de fuente al analizar los circuitos de ca. Puesto que estas técnicas ya se introdujeron en relación con los circuitos de cd, el principal propósito aquí será ilustrar con ejemplos.

El análisis de circuitos de ca suele implicar tres pasos.

> **Pasos para analizar circuitos de ca:**
>
> 1. **Transformar el circuito al dominio fasorial o de frecuencia.**
> 2. **Resolver el problema aplicando técnicas de circuitos (análisis nodal, análisis de malla, superposición, etcétera).**
> 3. **Transformar el fasor resultante al dominio del tiempo.**

El paso 1 no es necesario si el problema se especifica en el dominio de frecuencia. En el paso 2, el análisis se efectúa de la misma manera que el análisis de circuitos de cd, salvo que están implicados números complejos. Después de leer el capítulo 9, ya se sabe cómo manejar el paso 3.

> **Nota:** El análisis en el dominio de frecuencia de un circuito de ca por medio de fasores es mucho más fácil que el análisis del circuito en el dominio del tiempo.

Al final del capítulo se aprenderá a aplicar *PSpice* a la resolución de problemas de circuitos de ca. Por último, se aplicará el análisis de circuitos de ca a dos circuitos prácticos de ca: circuitos de osciladores y de transistores de ca.

## 10.2 Análisis nodal

La base del análisis nodal es la ley de la corriente de Kirchhoff (LCK). Dado que la LCK es válida en el caso de los fasores, como se demostró en la sección 9.6, es posible analizar circuitos de ca por medio del análisis nodal. Los siguientes ejemplos lo ilustrarán.

#### Ejemplo 10.1

Halle $i_x$ en el circuito de la figura 10.1 aplicando el análisis nodal.

![Circuito del ejemplo 10.1: fuente de 20 cos 4t V, resistor de 10 Ω, capacitor de 0.1 F, bobina de 1 H, fuente dependiente 2i_x y bobina de 0.5 H.](img/cap10/fig-10-01.png)

*Figura 10.1* Para el ejemplo 10.1.

<!-- p. 415 (PDF 443) -->

**Solución:**

Primero se convierte el circuito al dominio de frecuencia:

$$
\begin{aligned}
20\cos 4t \quad &\Rightarrow \quad 20\angle 0^\circ, \qquad \omega = 4\,\text{rad/s}\\
1\,\text{H} \quad &\Rightarrow \quad j\omega L = j4\\
0.5\,\text{H} \quad &\Rightarrow \quad j\omega L = j2\\
0.1\,\text{F} \quad &\Rightarrow \quad \frac{1}{j\omega C} = -j2.5
\end{aligned}
$$

Así, el circuito equivalente en el dominio de frecuencia es como se muestra en la figura 10.2.

![Circuito equivalente en el dominio de frecuencia: fuente de 20∠0° V, 10 Ω, −j2.5 Ω, j4 Ω, fuente dependiente 2I_x y j2 Ω, con los nodos V1 y V2.](img/cap10/fig-10-02.png)

*Figura 10.2* Circuito equivalente en el dominio de frecuencia del circuito de la figura 10.1.

Al aplicar la LCK al nodo 1,

$$
\frac{20 - \mathbf{V}_1}{10} = \frac{\mathbf{V}_1}{-j2.5} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{j4}
$$

o sea

$$
(1 + j1.5)\mathbf{V}_1 + j2.5\mathbf{V}_2 = 20 \tag{10.1.1}
$$

En el nodo 2,

$$
2\mathbf{I}_x + \frac{\mathbf{V}_1 - \mathbf{V}_2}{j4} = \frac{\mathbf{V}_2}{j2}
$$

Pero $\mathbf{I}_x = \mathbf{V}_1/-j2.5$. La sustitución de esto da por resultado

$$
\frac{2\mathbf{V}_1}{-j2.5} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{j4} = \frac{\mathbf{V}_2}{j2}
$$

Por simplificación se obtiene

$$
11\mathbf{V}_1 + 15\mathbf{V}_2 = 0 \tag{10.1.2}
$$

Las ecuaciones (10.1.1) y (10.1.2) pueden ponerse en forma matricial como

$$
\begin{bmatrix} 1 + j1.5 & j2.5\\ 11 & 15 \end{bmatrix}
\begin{bmatrix} \mathbf{V}_1\\ \mathbf{V}_2 \end{bmatrix}
= \begin{bmatrix} 20\\ 0 \end{bmatrix}
$$

Se obtienen los determinantes como

$$
\begin{aligned}
\Delta &= \begin{vmatrix} 1 + j1.5 & j2.5\\ 11 & 15 \end{vmatrix} = 15 - j5\\
\Delta_1 &= \begin{vmatrix} 20 & j2.5\\ 0 & 15 \end{vmatrix} = 300, \qquad
\Delta_2 = \begin{vmatrix} 1 + j1.5 & 20\\ 11 & 0 \end{vmatrix} = -220\\
\mathbf{V}_1 &= \frac{\Delta_1}{\Delta} = \frac{300}{15 - j5} = 18.97\angle 18.43^\circ\,\text{V}\\
\mathbf{V}_2 &= \frac{\Delta_2}{\Delta} = \frac{-220}{15 - j5} = 13.91\angle 198.3^\circ\,\text{V}
\end{aligned}
$$

<!-- p. 416 (PDF 444) -->

La corriente $\mathbf{I}_x$ está dada por

$$
\mathbf{I}_x = \frac{\mathbf{V}_1}{-j2.5} = \frac{18.97\angle 18.43^\circ}{2.5\angle -90^\circ} = 7.59\angle 108.4^\circ\,\text{A}
$$

Al transformar esto al dominio del tiempo,

$$
i_x = 7.59\cos(4t + 108.4^\circ)\,\text{A}
$$

#### Problema de práctica 10.1

Aplicando el análisis nodal, halle $v_1$ y $v_2$ en el circuito de la figura 10.3.

![Circuito del problema de práctica 10.1: fuente de corriente de 10 sen 2t A, 2 Ω, capacitor de 0.2 F, bobina de 2 H, 4 Ω y fuente dependiente de tensión 3v_x.](img/cap10/fig-10-03.png)

*Figura 10.3* Para el problema de práctica 10.1.

**Respuesta:** $v_1(t) = 11.32\,\text{sen}(2t + 60.01^\circ)\,\text{V}$, $v_2(t) = 33.02\,\text{sen}(2t + 57.12^\circ)\,\text{V}$.

#### Ejemplo 10.2

Calcule $\mathbf{V}_1$ y $\mathbf{V}_2$ en el circuito de la figura 10.4.

![Circuito del ejemplo 10.2: fuente de 3∠0° A, −j3 Ω, 4 Ω entre los nodos 1 y 2, fuente de 10∠45° V en paralelo con el resistor de 4 Ω, j6 Ω y 12 Ω.](img/cap10/fig-10-04.png)

*Figura 10.4* Para el ejemplo 10.2.

**Solución:**

Los nodos 1 y 2 forman un supernodo, como se indica en la figura 10.5. La aplicación de la LCK al supernodo da como resultado

$$
3 = \frac{\mathbf{V}_1}{-j3} + \frac{\mathbf{V}_2}{j6} + \frac{\mathbf{V}_2}{12}
$$

o sea

$$
36 = j4\mathbf{V}_1 + (1 - j2)\mathbf{V}_2 \tag{10.2.1}
$$

<!-- p. 417 (PDF 445) -->

![Supernodo formado por los nodos V1 y V2, con la fuente de 3 A y las impedancias −j3 Ω, j6 Ω y 12 Ω.](img/cap10/fig-10-05.png)

*Figura 10.5* Supernodo del circuito de la figura 10.4.

Pero una fuente de tensión está conectada entre los nodos 1 y 2, de modo que

$$
\mathbf{V}_1 = \mathbf{V}_2 + 10\angle 45^\circ \tag{10.2.2}
$$

La sustitución de la ecuación (10.2.2) en la ecuación (10.2.1) da por resultado

$$
36 - 40\angle 135^\circ = (1 + j2)\mathbf{V}_2 \quad \Rightarrow \quad \mathbf{V}_2 = 31.41\angle -87.18^\circ\,\text{V}
$$

Con base en la ecuación (10.2.2),

$$
\mathbf{V}_1 = \mathbf{V}_2 + 10\angle 45^\circ = 25.78\angle -70.48^\circ\,\text{V}
$$

#### Problema de práctica 10.2

Calcule $\mathbf{V}_1$ y $\mathbf{V}_2$ en el circuito que aparece en la figura 10.6.

![Circuito del problema de práctica 10.2: fuente de 15∠0° V, 4 Ω, j4 Ω, fuente de 20∠60° V entre V1 y V2, −j1 Ω y 2 Ω.](img/cap10/fig-10-06.png)

*Figura 10.6* Para el problema de práctica 10.2.

**Respuesta:** $\mathbf{V}_1 = 19.36\angle 69.67^\circ\,\text{V}$, $\mathbf{V}_2 = 3.376\angle 165.7^\circ\,\text{V}$.

## 10.3 Análisis de lazo

La ley de la tensión de Kirchhoff (LTK) constituye la base del análisis de lazo. La validez de la LTK para circuitos de ca se demostró en la sección 9.6 y se ilustra en los siguientes ejemplos. Tenga presente que la naturaleza misma del empleo del análisis de lazo es que debe aplicarse a circuitos planares.

#### Ejemplo 10.3

Determine la corriente $\mathbf{I}_o$ en el circuito de la figura 10.7 aplicando el análisis de lazo.

**Solución:**

Al aplicar la LTK al lazo 1 se obtiene

$$
(8 + j10 - j2)\mathbf{I}_1 - (-j2)\mathbf{I}_2 - j10\mathbf{I}_3 = 0 \tag{10.3.1}
$$

<!-- p. 418 (PDF 446) -->

![Circuito del ejemplo 10.3 con tres lazos: fuente de 5∠0° A, j10 Ω, 8 Ω, dos capacitores de −j2 Ω, 4 Ω y fuente de 20∠90° V; corrientes de lazo I1, I2, I3 e I_o.](img/cap10/fig-10-07.png)

*Figura 10.7* Para el ejemplo 10.3.

En cuanto al lazo 2,

$$
(4 - j2 - j2)\mathbf{I}_2 - (-j2)\mathbf{I}_1 - (-j2)\mathbf{I}_3 + 20\angle 90^\circ = 0 \tag{10.3.2}
$$

En cuanto al lazo 3, $\mathbf{I}_3 = 5$. Al sustituir esto en las ecuaciones (10.3.1) y (10.3.2) se obtiene

$$
(8 + j8)\mathbf{I}_1 + j2\mathbf{I}_2 = j50 \tag{10.3.3}
$$

$$
j2\mathbf{I}_1 + (4 - j4)\mathbf{I}_2 = -j20 - j10 \tag{10.3.4}
$$

Las ecuaciones (10.3.3) y (10.3.4) pueden ponerse en forma matricial como

$$
\begin{bmatrix} 8 + j8 & j2\\ j2 & 4 - j4 \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1\\ \mathbf{I}_2 \end{bmatrix}
= \begin{bmatrix} j50\\ -j30 \end{bmatrix}
$$

de donde se obtienen los determinantes

$$
\begin{aligned}
\Delta &= \begin{vmatrix} 8 + j8 & j2\\ j2 & 4 - j4 \end{vmatrix} = 32(1 + j)(1 - j) + 4 = 68\\
\Delta_2 &= \begin{vmatrix} 8 + j8 & j50\\ j2 & -j30 \end{vmatrix} = 340 - j240 = 416.17\angle -35.22^\circ\\
\mathbf{I}_2 &= \frac{\Delta_2}{\Delta} = \frac{416.17\angle -35.22^\circ}{68} = 6.12\angle -35.22^\circ\,\text{A}
\end{aligned}
$$

La corriente deseada es

$$
\mathbf{I}_o = -\mathbf{I}_2 = 6.12\angle 144.78^\circ\,\text{A}
$$

#### Problema de práctica 10.3

Halle $\mathbf{I}_o$ en la figura 10.8 aplicando el análisis de malla.

![Circuito del problema de práctica 10.3: fuente de 2∠0° A, −j2 Ω, 6 Ω, j4 Ω, 8 Ω y fuente de 10∠30° V; corriente I_o en el resistor de 8 Ω.](img/cap10/fig-10-08.png)

*Figura 10.8* Para el problema de práctica 10.3.

**Respuesta:** $1.194\angle 65.45^\circ\,\text{A}$.

<!-- p. 419 (PDF 447) -->

#### Ejemplo 10.4

Determine $\mathbf{V}_o$ en el circuito de la figura 10.9 aplicando el análisis de lazo.

![Circuito del ejemplo 10.4: fuente de 10∠0° V, −j4 Ω, 8 Ω, −j2 Ω, fuente de 4∠0° A, j5 Ω, 6 Ω y fuente de 3∠0° A; tensión V_o en el capacitor de −j2 Ω.](img/cap10/fig-10-09.png)

*Figura 10.9* Para el ejemplo 10.4.

**Solución:**

Como se señala en la figura 10.10, los lazos 3 y 4 forman una supermalla debido a la fuente de corriente entre los lazos. En cuanto al lazo 1, la LTK da por resultado

$$
-10 + (8 - j2)\mathbf{I}_1 - (-j2)\mathbf{I}_2 - 8\mathbf{I}_3 = 0
$$

o sea

$$
(8 - j2)\mathbf{I}_1 + j2\mathbf{I}_2 - 8\mathbf{I}_3 = 10 \tag{10.4.1}
$$

En cuanto al lazo 2,

$$
\mathbf{I}_2 = -3 \tag{10.4.2}
$$

En cuanto a la supermalla,

$$
(8 - j4)\mathbf{I}_3 - 8\mathbf{I}_1 + (6 + j5)\mathbf{I}_4 - j5\mathbf{I}_2 = 0 \tag{10.4.3}
$$

Debido a la fuente de corriente entre las mallas 3 y 4, en el nodo $A$,

$$
\mathbf{I}_4 = \mathbf{I}_3 + 4 \tag{10.4.4}
$$

■ **MÉTODO 1** En vez de resolver las cuatro ecuaciones anteriores, se reducen a dos por eliminación.

Al combinar las ecuaciones (10.4.1) y (10.4.2),

$$
(8 - j2)\mathbf{I}_1 - 8\mathbf{I}_3 = 10 + j6 \tag{10.4.5}
$$

Al combinar las ecuaciones (10.4.2) a (10.4.4),

$$
-8\mathbf{I}_1 + (14 + j)\mathbf{I}_3 = -24 - j35 \tag{10.4.6}
$$

![Análisis del circuito de la figura 10.9: lazos I1, I2, I3 e I4, con la supermalla formada por los lazos 3 y 4 alrededor de la fuente de 4 A y el nodo A.](img/cap10/fig-10-10.png)

*Figura 10.10* Análisis del circuito de la figura 10.9.

<!-- p. 420 (PDF 448) -->

De las ecuaciones (10.4.5) y (10.4.6) se obtiene la ecuación matricial

$$
\begin{bmatrix} 8 - j2 & -8\\ -8 & 14 + j \end{bmatrix}
\begin{bmatrix} \mathbf{I}_1\\ \mathbf{I}_3 \end{bmatrix}
= \begin{bmatrix} 10 + j6\\ -24 - j35 \end{bmatrix}
$$

Se obtienen los siguientes determinantes:

$$
\begin{aligned}
\Delta &= \begin{vmatrix} 8 - j2 & -8\\ -8 & 14 + j \end{vmatrix} = 112 + j8 - j28 + 2 - 64 = 50 - j20\\
\Delta_1 &= \begin{vmatrix} 10 + j6 & -8\\ -24 - j35 & 14 + j \end{vmatrix} = 140 + j10 + j84 - 6 - 192 - j280\\
&= -58 - j186
\end{aligned}
$$

La corriente $\mathbf{I}_1$ se obtiene como

$$
\mathbf{I}_1 = \frac{\Delta_1}{\Delta} = \frac{-58 - j186}{50 - j20} = 3.618\angle 274.5^\circ\,\text{A}
$$

La tensión requerida $\mathbf{V}_o$ es

$$
\begin{aligned}
\mathbf{V}_o &= -j2(\mathbf{I}_1 - \mathbf{I}_2) = -j2(3.618\angle 274.5^\circ + 3)\\
&= -7.2134 - j6.568 = 9.756\angle 222.32^\circ\,\text{V}
\end{aligned}
$$

■ **MÉTODO 2** Se puede usar *MATLAB* para resolver las ecuaciones (10.4.1) a (10.4.4). Primero se enuncian como

$$
\begin{bmatrix}
8 - j2 & j2 & -8 & 0\\
0 & 1 & 0 & 0\\
-8 & -j5 & 8 - j4 & 6 + j5\\
0 & 0 & -1 & 1
\end{bmatrix}
\begin{bmatrix} \mathbf{I}_1\\ \mathbf{I}_2\\ \mathbf{I}_3\\ \mathbf{I}_4 \end{bmatrix}
= \begin{bmatrix} 10\\ -3\\ 0\\ 4 \end{bmatrix} \tag{10.4.7a}
$$

o sea

$$
\mathbf{AI} = \mathbf{B}
$$

Al invertir $\mathbf{A}$ se puede obtener $\mathbf{I}$ como

$$
\mathbf{I} = \mathbf{A}^{-1}\mathbf{B} \tag{10.4.7b}
$$

Ahora se aplica *MATLAB*, de esta manera:

```matlab
>> A = [(8-j*2) j*2   -8       0;
        0       1     0        0;
        -8      -j*5  (8-j*4)  (6+j*5);
        0       0     -1       1];
>> B = [10 -3 0 4]’;
>> I = inv(A)*B

I =
  0.2828 - 3.6069i
  -3.0000
  -1.8690 - 4.4276i
   2.1310 - 4.4276i
>> Vo = -2*j*(I(1) - I(2))

Vo =
  -7.2138 - 6.5655i
```

como se obtuvo anteriormente.

<!-- p. 421 (PDF 449) -->

#### Problema de práctica 10.4

Calcule la corriente $\mathbf{I}_o$ en el circuito de la figura 10.11.

![Circuito del problema de práctica 10.4: fuente de 50∠0° V, 10 Ω, puente con −j4 Ω, j8 Ω, 5 Ω y −j6 Ω, y fuente de corriente de 2∠0° A en la diagonal; corriente I_o en el resistor de 10 Ω.](img/cap10/fig-10-11.png)

*Figura 10.11* Para el problema de práctica 10.4.

**Respuesta:** $5.075\angle 5.943^\circ\,\text{A}$.

## 10.4 Teorema de superposición

Dado que los circuitos de ca son lineales, el teorema de superposición se aplica a ellos del mismo modo que a los circuitos de cd. Este teorema cobra importancia si el circuito tiene fuentes que operan a *diferentes* frecuencias. En este caso, puesto que las impedancias dependen de la frecuencia, se debe tener un circuito diferente en el dominio de frecuencia para cada frecuencia. La respuesta total debe obtenerse sumando las respuestas individuales en el dominio del *tiempo*. Es incorrecto tratar de sumar las respuestas en el dominio fasorial o de frecuencia. ¿Por qué? Porque el factor exponencial $e^{j\omega t}$ está implícito en el análisis senoidal, y ese factor alteraría cada frecuencia angular $\omega$. Por lo tanto, no tendría sentido sumar respuestas a diferentes frecuencias en el dominio fasorial. Así, cuando un circuito tiene fuentes que operan a diferentes frecuencias, se deben sumar las respuestas debidas a las frecuencias individuales en el dominio del tiempo.

#### Ejemplo 10.5

Aplique el teorema de superposición para hallar $\mathbf{I}_o$ en el circuito de la figura 10.7.

**Solución:**

Sea

$$
\mathbf{I}_o = \mathbf{I}'_o + \mathbf{I}''_o \tag{10.5.1}
$$

donde $\mathbf{I}'_o$ e $\mathbf{I}''_o$ se deben a las fuentes de tensión y de corriente, respectivamente. Para hallar $\mathbf{I}'_o$ considérese el circuito de la figura 10.12*a*). Si tomamos que $\mathbf{Z}$ es la combinación en paralelo de $-j2$ y $8 + j10$, entonces

$$
\mathbf{Z} = \frac{-j2(8 + j10)}{-2j + 8 + j10} = 0.25 - j2.25
$$

y la corriente $\mathbf{I}'_o$ es

$$
\mathbf{I}'_o = \frac{j20}{4 - j2 + \mathbf{Z}} = \frac{j20}{4.25 - j4.25}
$$

o sea

$$
\mathbf{I}'_o = -2.353 + j2.353 \tag{10.5.2}
$$

![Solución del ejemplo 10.5: a) circuito con sólo la fuente de j20 V y la corriente I'_o; b) circuito con sólo la fuente de 5 A, con las corrientes de lazo I1, I2, I3 y la corriente I''_o.](img/cap10/fig-10-12.png)

*Figura 10.12* Solución del ejemplo 10.5.

Para obtener $\mathbf{I}''_o$ se considera el circuito de la figura 10.12*b*). En el caso del lazo 1,

$$
(8 + j8)\mathbf{I}_1 - j10\mathbf{I}_3 + j2\mathbf{I}_2 = 0 \tag{10.5.3}
$$

En el del lazo 2,

$$
(4 - j4)\mathbf{I}_2 + j2\mathbf{I}_1 + j2\mathbf{I}_3 = 0 \tag{10.5.4}
$$

En el del lazo 3,

$$
\mathbf{I}_3 = 5 \tag{10.5.5}
$$

<!-- p. 422 (PDF 450) -->

A partir de las ecuaciones (10.5.4) y (10.5.5),

$$
(4 - j4)\mathbf{I}_2 + j2\mathbf{I}_1 + j10 = 0
$$

La expresión de $\mathbf{I}_1$ en términos de $\mathbf{I}_2$ da como resultado

$$
\mathbf{I}_1 = (2 + j2)\mathbf{I}_2 - 5 \tag{10.5.6}
$$

Al sustituir las ecuaciones (10.5.5) y (10.5.6) en la ecuación (10.5.3) se obtiene

$$
(8 + j8)[(2 + j2)\mathbf{I}_2 - 5] - j50 + j2\mathbf{I}_2 = 0
$$

o sea

$$
\mathbf{I}_2 = \frac{90 - j40}{34} = 2.647 - j1.176
$$

La corriente $\mathbf{I}''_o$ se obtiene como

$$
\mathbf{I}''_o = -\mathbf{I}_2 = -2.647 + j1.176 \tag{10.5.7}
$$

Con base en las ecuaciones (10.5.2) y (10.5.7) se escribe

$$
\mathbf{I}_o = \mathbf{I}'_o + \mathbf{I}''_o = -5 + j3.529 = 6.12\angle 144.78^\circ\,\text{A}
$$

lo cual concuerda con lo obtenido en el ejemplo 10.3. Cabe señalar que aplicar el teorema de superposición no es la mejor manera de resolver este problema. Al parecer, se ha vuelto doblemente difícil al emplear la superposición. En cambio, en el ejemplo 10.6 la superposición es evidentemente el método más fácil.

#### Problema de práctica 10.5

Halle la corriente $\mathbf{I}_o$ en el circuito de la figura 10.8 aplicando el teorema de superposición.

**Respuesta:** $1.194\angle 65.45^\circ\,\text{A}$.

#### Ejemplo 10.6

Halle $v_o$ en el circuito de la figura 10.13 aplicando el teorema de superposición.

![Circuito del ejemplo 10.6: fuente de 10 cos 2t V, bobina de 2 H, fuente de corriente de 2 sen 5t A, resistor de 1 Ω con la tensión v_o, capacitor de 0.1 F, 4 Ω y fuente de 5 V.](img/cap10/fig-10-13.png)

*Figura 10.13* Para el ejemplo 10.6.

**Solución:**

Como el circuito opera a tres frecuencias diferentes ($\omega = 0$ para la fuente de tensión de cd), una manera de obtener una solución es aplicar la superposición, la cual descompone el problema en problemas de una sola frecuencia. Sea entonces que

$$
v_o = v_1 + v_2 + v_3 \tag{10.6.1}
$$

<!-- p. 423 (PDF 451) -->

donde $v_1$ se debe a la fuente de tensión de cd de 5 V, $v_2$ a la fuente de tensión $10\cos 2t$ V y $v_3$ a la fuente de corriente $2\,\text{sen}\,5t$ A.

Para hallar $v_1$ se eliminan todas las fuentes menos la fuente de cd de 5 V. Recuérdese que, en estado estable, un capacitor es un circuito abierto en cd, mientras que un inductor es un cortocircuito en cd. Hay una forma alterna de considerar esto. Puesto que $\omega = 0$, $j\omega L = 0$, $1/j\omega C = \infty$. De uno u otro modo, el circuito equivalente se muestra en la figura 10.14*a*). Mediante la división de tensión,

$$
-v_1 = \frac{1}{1 + 4}(5) = 1\,\text{V} \tag{10.6.2}
$$

Para hallar $v_2$ se igualan a cero tanto la fuente de 5 V como la fuente de corriente $2\,\text{sen}\,5t$ y se transforma el circuito al dominio de frecuencia.

$$
\begin{aligned}
10\cos 2t \quad &\Rightarrow \quad 10\angle 0^\circ, \qquad \omega = 2\,\text{rad/s}\\
2\,\text{H} \quad &\Rightarrow \quad j\omega L = j4\,\Omega\\
0.1\,\text{F} \quad &\Rightarrow \quad \frac{1}{j\omega C} = -j5\,\Omega
\end{aligned}
$$

El circuito equivalente se muestra en la figura 10.14*b*). Sea

$$
\mathbf{Z} = -j5 \parallel 4 = \frac{-j5 \times 4}{4 - j5} = 2.439 - j1.951
$$

![Solución del ejemplo 10.6: a) circuito con sólo la fuente de cd de 5 V; b) circuito con sólo la fuente de 10∠0° V; c) circuito con sólo la fuente de corriente de 2∠−90° A.](img/cap10/fig-10-14.png)

*Figura 10.14* Solución del ejemplo 10.6: *a*) eliminación de todas las fuentes excepto la fuente de cd de 5 V, *b*) eliminación de todas las fuentes excepto la fuente de tensión de ca, *c*) eliminación de todas las fuentes en cero excepto la fuente de corriente de ca.

Mediante la división de tensión,

$$
\mathbf{V}_2 = \frac{1}{1 + j4 + \mathbf{Z}}(10\angle 0^\circ) = \frac{10}{3.439 + j2.049} = 2.498\angle -30.79^\circ
$$

En el dominio del tiempo,

$$
v_2 = 2.498\cos(2t - 30.79^\circ) \tag{10.6.3}
$$

Para obtener $v_3$ se eliminan las fuentes de tensión y se transforma lo que queda del circuito al dominio de frecuencia.

$$
\begin{aligned}
2\,\text{sen}\,5t \quad &\Rightarrow \quad 2\angle -90^\circ, \qquad \omega = 5\,\text{rad/s}\\
2\,\text{H} \quad &\Rightarrow \quad j\omega L = j10\,\Omega\\
0.1\,\text{F} \quad &\Rightarrow \quad \frac{1}{j\omega C} = -j2\,\Omega
\end{aligned}
$$

<!-- p. 424 (PDF 452) -->

El circuito equivalente se presenta en la figura 10.14*c*). Sea

$$
\mathbf{Z}_1 = -j2 \parallel 4 = \frac{-j2 \times 4}{4 - j2} = 0.8 - j1.6\,\Omega
$$

Mediante la división de corriente,

$$
\begin{aligned}
\mathbf{I}_1 &= \frac{j10}{j10 + 1 + \mathbf{Z}_1}(2\angle -90^\circ)\,\text{A}\\
\mathbf{V}_3 &= \mathbf{I}_1 \times 1 = \frac{j10}{1.8 + j8.4}(-j2) = 2.328\angle -80^\circ\,\text{V}
\end{aligned}
$$

En el dominio de tiempo

$$
v_3 = 2.33\cos(5t - 80^\circ) = 2.33\,\text{sen}(5t + 10^\circ)\,\text{V} \tag{10.6.4}
$$

Al sustituir las ecuaciones (10.6.2) a (10.6.4) en la ecuación (10.6.1) se tiene

$$
v_o(t) = -1 + 2.498\cos(2t - 30.79^\circ) + 2.33\,\text{sen}(5t + 10^\circ)\,\text{V}
$$

#### Problema de práctica 10.6

Calcule $v_o$ en el circuito de la figura 10.15 aplicando el teorema de superposición.

![Circuito del problema de práctica 10.6: fuente de 30 sen 5t V, 8 Ω, capacitor de 0.2 F con la tensión v_o, bobina de 1 H y fuente de corriente de 2 cos 10t A.](img/cap10/fig-10-15.png)

*Figura 10.15* Para el problema de práctica 10.6.

**Respuesta:** $4.631\,\text{sen}(5t - 81.12^\circ) + 1.051\cos(10t - 86.24^\circ)\,\text{V}$.

## 10.5 Transformación de fuentes

Como se indica en la figura 10.16, la transformación de fuente en el dominio de frecuencia implica transformar una fuente de tensión en serie con una impedancia a una fuente de corriente en paralelo con dicha impedancia, o viceversa. Al pasar de un tipo de fuente a otro, se debe tener presente la siguiente relación:

$$
\mathbf{V}_s = \mathbf{Z}_s\mathbf{I}_s \quad \Leftrightarrow \quad \mathbf{I}_s = \frac{\mathbf{V}_s}{\mathbf{Z}_s} \tag{10.1}
$$

<!-- p. 425 (PDF 453) -->

![Transformación de fuentes: fuente de tensión V_s en serie con Z_s equivale a fuente de corriente I_s en paralelo con Z_s, entre las terminales a y b.](img/cap10/fig-10-16.png)

*Figura 10.16* Transformación de fuentes.

#### Ejemplo 10.7

Calcule $\mathbf{V}_x$ en el circuito de la figura 10.17 aplicando el método de transformación de fuente.

![Circuito del ejemplo 10.7: fuente de 20∠−90° V, 5 Ω, rama de 3 Ω y j4 Ω, 4 Ω, −j13 Ω y 10 Ω con la tensión V_x.](img/cap10/fig-10-17.png)

*Figura 10.17* Para el ejemplo 10.7.

**Solución:**

Se transforma la fuente de tensión en fuente de corriente y se obtiene el circuito de la figura 10.18*a*), donde

$$
\mathbf{I}_s = \frac{20\angle -90^\circ}{5} = 4\angle -90^\circ = -j4\,\text{A}
$$

La combinación en paralelo de la resistencia de $5\,\Omega$ y la impedancia $(3 + j4)$ da

$$
\mathbf{Z}_1 = \frac{5(3 + j4)}{8 + j4} = 2.5 + j1.25\,\Omega
$$

La conversión de la fuente de corriente en fuente de tensión produce el circuito de la figura 10.18*b*), donde

$$
\mathbf{V}_s = \mathbf{I}_s\mathbf{Z}_1 = -j4(2.5 + j1.25) = 5 - j10\,\text{V}
$$

![Solución del circuito de la figura 10.17: a) con la fuente de corriente I_s = −j4 A; b) con la fuente de tensión V_s = 5 − j10 V en serie con 2.5 Ω, j1.25 Ω, 4 Ω, −j13 Ω y 10 Ω.](img/cap10/fig-10-18.png)

*Figura 10.18* Solución del circuito de la figura 10.17.

Mediante la división de tensión,

$$
\mathbf{V}_x = \frac{10}{10 + 2.5 + j1.25 + 4 - j13}(5 - j10) = 5.519\angle -28^\circ\,\text{V}
$$

<!-- p. 426 (PDF 454) -->

#### Problema de práctica 10.7

Halle $\mathbf{I}_o$ en el circuito de la figura 10.19 aplicando el concepto de transformación de fuente.

![Circuito del problema de práctica 10.7: fuente de corriente de 4∠90° A, rama de 4 Ω y −j3 Ω, 2 Ω, j1 Ω, j5 Ω y rama de 1 Ω y −j2 Ω con la corriente I_o.](img/cap10/fig-10-19.png)

*Figura 10.19* Para el problema de práctica 10.7.

**Respuesta:** $3.288\angle 99.46^\circ\,\text{A}$.

## 10.6 Circuitos equivalentes de Thevenin y Norton

![Equivalente de Thevenin: un circuito lineal entre las terminales a y b se remplaza por una fuente V_Th en serie con Z_Th.](img/cap10/fig-10-20.png)

*Figura 10.20* Equivalente de Thevenin.

Los teoremas de Thevenin y Norton se aplican a los circuitos de ca de la misma manera que a los circuitos de cd. El único esfuerzo adicional surge de la necesidad de manipular números complejos. La versión en el dominio de frecuencia de un circuito equivalente de Thevenin se representa gráficamente en la figura 10.20, donde un circuito lineal se remplaza por una fuente de tensión en serie con una impedancia. El circuito equivalente de Norton se ilustra en la figura 10.21, donde un circuito lineal se remplaza por una fuente de corriente en paralelo con una impedancia. Tenga presente que estos dos circuitos equivalentes se relacionan en esta forma:

$$
\mathbf{V}_\text{Th} = \mathbf{Z}_N\mathbf{I}_N, \qquad \mathbf{Z}_\text{Th} = \mathbf{Z}_N \tag{10.2}
$$

![Equivalente de Norton: un circuito lineal entre las terminales a y b se remplaza por una fuente de corriente I_N en paralelo con Z_N.](img/cap10/fig-10-21.png)

*Figura 10.21* Equivalente de Norton.

justo como en la transformación de fuente. $\mathbf{V}_\text{Th}$ es la tensión de circuito abierto, mientras que $\mathbf{I}_N$ es la corriente de cortocircuito.

Si el circuito tiene fuentes que operan a diferentes frecuencias (véase como muestra el ejemplo 10.6), el circuito equivalente de Thevenin o de Norton debe determinarse para cada frecuencia. Esto conduce a circuitos equivalentes totalmente distintos, uno por cada frecuencia, no a un solo circuito equivalente con fuentes equivalentes e impedancias equivalentes.

#### Ejemplo 10.8

Obtenga el equivalente de Thevenin en las terminales *a-b* del circuito de la figura 10.22.

![Circuito del ejemplo 10.8: fuente de 120∠75° V que alimenta un puente con −j6 Ω, 4 Ω, 8 Ω y j12 Ω entre los nodos c, d, e y f; terminales a y b en la diagonal.](img/cap10/fig-10-22.png)

*Figura 10.22* Para el ejemplo 10.8.

<!-- p. 427 (PDF 455) -->

**Solución:**

Se halla $\mathbf{Z}_\text{Th}$ poniendo la fuente de tensión en cero. Como se advierte en la figura 10.23*a*), la resistencia de $8\,\Omega$ está ahora en paralelo con la reactancia $-j6$, de modo que su combinación da como resultado

$$
\mathbf{Z}_1 = -j6 \parallel 8 = \frac{-j6 \times 8}{8 - j6} = 2.88 - j3.84\,\Omega
$$

De igual manera, la resistencia de $4\,\Omega$ está en paralelo con la reactancia $j12$ y su combinación produce

$$
\mathbf{Z}_2 = 4 \parallel j12 = \frac{j12 \times 4}{4 + j12} = 3.6 + j1.2\,\Omega
$$

![Solución del circuito de la figura 10.22: a) circuito con la fuente en cero para hallar Z_Th entre a y b; b) circuito con la fuente de 120∠75° V, las corrientes I1 e I2 y la tensión V_Th entre a y b.](img/cap10/fig-10-23.png)

*Figura 10.23* Solución del circuito de la figura 10.22: *a*) determinación de $\mathbf{Z}_\text{Th}$, *b*) determinación de $\mathbf{V}_\text{Th}$.

La impedancia de Thevenin es la combinación en serie de $\mathbf{Z}_1$ y $\mathbf{Z}_2$; es decir,

$$
\mathbf{Z}_\text{Th} = \mathbf{Z}_1 + \mathbf{Z}_2 = 6.48 - j2.64\,\Omega
$$

Para hallar $\mathbf{V}_\text{Th}$ considérese el circuito de la figura 10.23*b*). Las corrientes $\mathbf{I}_1$ e $\mathbf{I}_2$ se obtienen como

$$
\mathbf{I}_1 = \frac{120\angle 75^\circ}{8 - j6}\,\text{A}, \qquad \mathbf{I}_2 = \frac{120\angle 75^\circ}{4 + j12}\,\text{A}
$$

La aplicación de la LTK a lo largo del lazo *bcdeab* en la figura 10.23*b*) produce

$$
\mathbf{V}_\text{Th} - 4\mathbf{I}_2 + (-j6)\mathbf{I}_1 = 0
$$

o sea

$$
\begin{aligned}
\mathbf{V}_\text{Th} = 4\mathbf{I}_2 + j6\mathbf{I}_1 &= \frac{480\angle 75^\circ}{4 + j12} + \frac{720\angle 75^\circ + 90^\circ}{8 - j6}\\
&= 37.95\angle 3.43^\circ + 72\angle 201.87^\circ\\
&= -28.936 - j24.55 = 37.95\angle 220.31^\circ\,\text{V}
\end{aligned}
$$

<!-- p. 428 (PDF 456) -->

#### Problema de práctica 10.8

Halle el equivalente de Thevenin en las terminales *a-b* del circuito de la figura 10.24.

![Circuito del problema de práctica 10.8: fuente de 30∠20° V, 6 Ω, j2 Ω, −j4 Ω y 10 Ω, con las terminales a y b.](img/cap10/fig-10-24.png)

*Figura 10.24* Para el problema de práctica 10.8.

**Respuesta:** $\mathbf{Z}_\text{Th} = 12.4 - j3.2\,\Omega$, $\mathbf{V}_\text{Th} = 18.97\angle -51.57^\circ\,\text{V}$.

#### Ejemplo 10.9

Halle el equivalente de Thevenin del circuito de la figura 10.25 visto desde las terminales *a-b*.

![Circuito del ejemplo 10.9: fuente de 15∠0° A, rama de 2 Ω y −j4 Ω con la corriente I_o, 4 Ω, j3 Ω y fuente dependiente de corriente 0.5I_o entre las terminales a y b.](img/cap10/fig-10-25.png)

*Figura 10.25* Para el ejemplo 10.9.

**Solución:**

Para hallar $\mathbf{V}_\text{Th}$ se aplica la LCK al nodo 1 de la figura 10.26*a*),

$$
15 = \mathbf{I}_o + 0.5\mathbf{I}_o \quad \Rightarrow \quad \mathbf{I}_o = 10\,\text{A}
$$

Al aplicar la LTK a la malla de la derecha en la figura 10.26*a*) se obtiene

$$
-\mathbf{I}_o(2 - j4) + 0.5\mathbf{I}_o(4 + j3) + \mathbf{V}_\text{Th} = 0
$$

o sea

$$
\mathbf{V}_\text{Th} = 10(2 - j4) - 5(4 + j3) = -j55
$$

Así, la tensión de Thevenin es

$$
\mathbf{V}_\text{Th} = 55\angle -90^\circ\,\text{V}
$$

![Solución del problema de la figura 10.25: a) circuito con la fuente de 15 A para hallar V_Th; b) circuito con una fuente de prueba I_s = 3∠0° A en las terminales a-b para hallar Z_Th.](img/cap10/fig-10-26.png)

*Figura 10.26* Solución del problema de la figura 10.25: *a*) determinación de $\mathbf{V}_\text{Th}$, *b*) determinación de $\mathbf{Z}_\text{Th}$.

<!-- p. 429 (PDF 457) -->

Para obtener $\mathbf{Z}_\text{Th}$ se elimina la fuente independiente. Debido a la presencia de la fuente de corriente dependiente, se conecta una fuente de corriente de 3 A (3 es un valor arbitrario elegido por comodidad aquí, pues es divisible entre la suma de las corrientes que salen del nodo) a las terminales *a-b*, como se observa en la figura 10.26*b*). En ese nodo, la LCK produce

$$
3 = \mathbf{I}_o + 0.5\mathbf{I}_o \quad \Rightarrow \quad \mathbf{I}_o = 2\,\text{A}
$$

La aplicación de la LTK a la malla externa de la figura 10.26*b*) produce

$$
\mathbf{V}_s = \mathbf{I}_o(4 + j3 + 2 - j4) = 2(6 - j)
$$

La impedancia de Thevenin es

$$
\mathbf{Z}_\text{Th} = \frac{\mathbf{V}_s}{\mathbf{I}_s} = \frac{2(6 - j)}{3} = 4 - j0.6667\,\Omega
$$

#### Problema de práctica 10.9

Determine el equivalente de Thevenin del circuito de la figura 10.27 visto desde las terminales *a-b*.

![Circuito del problema de práctica 10.9: 8 Ω y j4 Ω con la tensión V_o, fuente de corriente de 5∠0° A, rama de −j2 Ω y 4 Ω, y fuente dependiente de corriente 0.2V_o entre las terminales a y b.](img/cap10/fig-10-27.png)

*Figura 10.27* Para el problema de práctica 10.9.

**Respuesta:** $\mathbf{Z}_\text{Th} = 4.473\angle -7.64^\circ\,\Omega$, $\mathbf{V}_\text{Th} = 7.35\angle 72.9^\circ\,\text{V}$.

#### Ejemplo 10.10

Obtenga la corriente $\mathbf{I}_o$ en la figura 10.28 aplicando el teorema de Norton.

![Circuito del ejemplo 10.10: fuente de 40∠90° V, 5 Ω, 8 Ω, −j2 Ω, fuente de corriente de 3∠0° A, rama de 10 Ω y j4 Ω, y carga de 20 Ω y j15 Ω con la corriente I_o entre a y b.](img/cap10/fig-10-28.png)

*Figura 10.28* Para el ejemplo 10.10.

**Solución:**

El primer objetivo es encontrar el equivalente de Norton entre las terminales *a-b*. $\mathbf{Z}_N$ se halla de la misma manera que $\mathbf{Z}_\text{Th}$. Se ponen las fuentes en cero, como se indica en la figura 10.29*a*). En ésta es evidente que las impedancias $(8 - j2)$ y $(10 + j4)$ están en cortocircuito, de manera que

$$
\mathbf{Z}_N = 5\,\Omega
$$

Para obtener $\mathbf{I}_N$ se ponen en cortocircuito las terminales *a-b*, como se muestra en la figura 10.29*b*), y se aplica el análisis de lazos. Nótese que los lazos 2 y 3 forman una supermalla, a causa de la fuente de corriente que les une. En cuanto al lazo 1,

$$
-j40 + (18 + j2)\mathbf{I}_1 - (8 - j2)\mathbf{I}_2 - (10 + j4)\mathbf{I}_3 = 0 \tag{10.10.1}
$$

<!-- p. 430 (PDF 458) -->

![Solución del circuito de la figura 10.28: a) circuito con las fuentes en cero para hallar Z_N; b) terminales a-b en cortocircuito con los lazos I1, I2, I3 y la corriente I_N; c) equivalente de Norton 3 + j8 en paralelo con 5 y la carga 20 + j15.](img/cap10/fig-10-29.png)

*Figura 10.29* Solución del circuito de la figura 10.28: *a*) determinación de $\mathbf{Z}_N$, *b*) determinación de $\mathbf{V}_N$, *c*) cálculo de $\mathbf{I}_o$.

<!-- errata?: en la leyenda, b) debería decir "determinación de I_N" (la figura 10.29b) obtiene la corriente de Norton I_N, no V_N). -->

En cuanto a la supermalla,

$$
(13 - j2)\mathbf{I}_2 + (10 + j4)\mathbf{I}_3 - (18 + j2)\mathbf{I}_1 = 0 \tag{10.10.2}
$$

En el nodo $a$, debido a la fuente de corriente entre los lazos 2 y 3,

$$
\mathbf{I}_3 = \mathbf{I}_2 + 3 \tag{10.10.3}
$$

La suma de las ecuaciones (10.10.1) y (10.10.2) da como resultado

$$
-j40 + 5\mathbf{I}_2 = 0 \quad \Rightarrow \quad \mathbf{I}_2 = j8
$$

A partir de la ecuación (10.10.3),

$$
\mathbf{I}_3 = \mathbf{I}_2 + 3 = 3 + j8
$$

La corriente de Norton es

$$
\mathbf{I}_N = \mathbf{I}_3 = (3 + j8)\,\text{A}
$$

En la figura 10.29*c*) se muestra el circuito equivalente de Norton así como la impedancia en las terminales *a-b*. Por división de corriente,

$$
\mathbf{I}_o = \frac{5}{5 + 20 + j15}\mathbf{I}_N = \frac{3 + j8}{5 + j3} = 1.465\angle 38.48^\circ\,\text{A}
$$

#### Problema de práctica 10.10

Determine el equivalente de Norton del circuito de la figura 10.30 visto desde las terminales *a-b*. Use el equivalente para hallar $\mathbf{I}_o$.

![Circuito del problema de práctica 10.10: fuente de 20∠0° V, 4 Ω, j2 Ω, 8 Ω, 1 Ω, −j3 Ω, fuente de corriente de 4∠−90° A y carga de 10 Ω y −j5 Ω con la corriente I_o entre a y b.](img/cap10/fig-10-30.png)

*Figura 10.30* Para el problema de práctica 10.10.

**Respuesta:** $\mathbf{Z}_N = 3.176 + j0.706\,\Omega$, $\mathbf{I}_N = 8.396\angle -32.68^\circ\,\text{A}$, $\mathbf{I}_o = 1.971\angle -2.101^\circ\,\text{A}$.

<!-- p. 431 (PDF 459) -->

## 10.7 Circuitos de ca con amplificadores operacionales

Los tres pasos enunciados en la sección 10.1 también se aplican a los circuitos de amplificadores operacionales, siempre y cuando el amplificador operacional opere en la región lineal. Como de costumbre, se supondrán amplificadores operacionales ideales. (Véase la sección 5.2.) Como se explicó en el capítulo 5, la clave para analizar circuitos de amplificadores operacionales es tener en cuenta dos importantes propiedades de un amplificador operacional ideal:

1. Ninguna corriente entra a ninguna de sus terminales de entrada.
2. La tensión en sus terminales de entrada es de cero.

Los siguientes ejemplos ilustrarán estas ideas.

#### Ejemplo 10.11

Determine $v_o(t)$ en el circuito de amplificador operacional de la figura 10.31*a*) si $v_s = 3\cos 1\,000t$ V.

![Circuito del ejemplo 10.11: a) amplificador operacional con resistores de 10 kΩ y 20 kΩ y capacitores de 0.2 μF y 0.1 μF, en el dominio del tiempo; b) el mismo circuito en el dominio de frecuencia, con la fuente de 3∠0° V, −j5 kΩ y −j10 kΩ, y los nodos 1 y 2.](img/cap10/fig-10-31.png)

*Figura 10.31* Para el ejemplo 10.11: *a*) circuito original en el dominio del tiempo, *b*) su equivalente en el dominio de frecuencia.

**Solución:**

Primero se transforma el circuito al dominio de frecuencia, como se advierte en la figura 10.31*b*), donde $\mathbf{V}_s = 3\angle 0^\circ$, $\omega = 1\,000\,\text{rad/s}$. Al aplicar la LCK al nodo 1 se obtiene

$$
\frac{3\angle 0^\circ - \mathbf{V}_1}{10} = \frac{\mathbf{V}_1}{-j5} + \frac{\mathbf{V}_1 - 0}{10} + \frac{\mathbf{V}_1 - \mathbf{V}_o}{20}
$$

o sea

$$
6 = (5 + j4)\mathbf{V}_1 - \mathbf{V}_o \tag{10.11.1}
$$

En el nodo 2, la LCK produce

$$
\frac{\mathbf{V}_1 - 0}{10} = \frac{0 - \mathbf{V}_o}{-j10}
$$

lo que conduce a

$$
\mathbf{V}_1 = -j\mathbf{V}_o \tag{10.11.2}
$$

La sustitución de la ecuación (10.11.2) en la ecuación (10.11.1) produce

$$
\begin{aligned}
6 &= -j(5 + j4)\mathbf{V}_o - \mathbf{V}_o = (3 - j5)\mathbf{V}_o\\
\mathbf{V}_o &= \frac{6}{3 - j5} = 1.029\angle 59.04^\circ
\end{aligned}
$$

Así,

$$
v_o(t) = 1.029\cos(1\,000t + 59.04^\circ)\,\text{V}
$$

<!-- p. 432 (PDF 460) -->

#### Problema de práctica 10.11

Halle $v_o$ e $i_o$ en el circuito de amplificador operacional de la figura 10.32. Sea $v_s = 2\cos 5\,000t$ V.

![Circuito del problema de práctica 10.11: seguidor de tensión precedido por resistores de 10 kΩ y 20 kΩ y capacitores de 10 nF y 20 nF; corriente de salida i_o.](img/cap10/fig-10-32.png)

*Figura 10.32* Para el problema de práctica 10.11.

**Respuesta:** $0.667\,\text{sen}\,5\,000t$ V, $66.67\,\text{sen}\,5\,000t$ $\mu$A.

#### Ejemplo 10.12

Calcule la ganancia en lazo cerrado y el desplazamiento de fase del circuito de la figura 10.33. Suponga que $R_1 = R_2 = 10\,\text{k}\Omega$, $C_1 = 2\,\mu\text{F}$, $C_2 = 1\,\mu\text{F}$ y $\omega = 200\,\text{rad/s}$.

![Circuito del ejemplo 10.12: amplificador inversor con R1 y C1 en serie a la entrada y R2 en paralelo con C2 en la retroalimentación.](img/cap10/fig-10-33.png)

*Figura 10.33* Para el ejemplo 10.12.

**Solución:**

Las impedancias de retroalimentación y de entrada se calculan en esta forma:

$$
\begin{aligned}
\mathbf{Z}_f &= R_2 \,\Big\|\, \frac{1}{j\omega C_2} = \frac{R_2}{1 + j\omega R_2C_2}\\
\mathbf{Z}_i &= R_1 + \frac{1}{j\omega C_1} = \frac{1 + j\omega R_1C_1}{j\omega C_1}
\end{aligned}
$$

Puesto que el circuito de la figura 10.33 es un amplificador inversor, la ganancia en lazo cerrado lo proporciona

$$
\mathbf{G} = \frac{\mathbf{V}_o}{\mathbf{V}_s} = -\frac{\mathbf{Z}_f}{\mathbf{Z}_i} = \frac{-j\omega C_1R_2}{(1 + j\omega R_1C_1)(1 + j\omega R_2C_2)}
$$

Al sustituir los valores dados de $R_1$, $R_2$, $C_1$, $C_2$ y $\omega$ se obtiene

$$
\mathbf{G} = \frac{-j4}{(1 + j4)(1 + j2)} = 0.434\angle 130.6^\circ
$$

Así, la ganancia en lazo cerrado es de 0.434 y el desplazamiento de fase de 130.6°.

#### Problema de práctica 10.12

Obtenga la ganancia de lazo cerrado y el corrimiento de fase del circuito de la figura 10.34. Sea $R = 10\,\text{k}\Omega$, $C = 1\,\mu\text{F}$ y $\omega = 1\,000\,\text{rad/s}$.

![Circuito del problema de práctica 10.12: amplificador no inversor con R a tierra y R en paralelo con C en la retroalimentación.](img/cap10/fig-10-34.png)

*Figura 10.34* Para el problema de práctica 10.12.

**Respuesta:** $1.015$, $-5.599^\circ$.

<!-- p. 433 (PDF 461) -->

## 10.8 Análisis de ca con el uso de *PSpice*

*PSpice* proporciona una gran ayuda en la tediosa tarea de manipular números complejos en el análisis de circuitos de ca. El procedimiento para el uso de *PSpice* en el análisis de ca es muy similar al requerido para el análisis de cd. El lector debe consultar la sección D.5 del apéndice D con objeto de hacer un repaso de conceptos de *PSpice* para el análisis de ca. El análisis de circuitos de ca se realiza en el dominio fasorial o de frecuencia, y todas las fuentes deben tener la misma frecuencia. Aunque el análisis de ca con *PSpice* implica el uso de AC Sweep, el análisis en este capítulo requiere una sola frecuencia $f = \omega/2\pi$. El archivo de salida de *PSpice* contiene fasores de tensión y de corriente. De ser necesario, las impedancias pueden calcularse utilizando las tensiones y corrientes del archivo de salida.

#### Ejemplo 10.13

Obtenga $v_o$ e $i_o$ en el circuito de la figura 10.35 usando *PSpice*.

![Circuito del ejemplo 10.13: fuente de 8 sen(1 000t + 50°) V, 4 kΩ, capacitor de 2 μF con la corriente i_o, bobina de 50 mH, fuente dependiente de corriente 0.5i_o y resistor de 2 kΩ con la tensión v_o.](img/cap10/fig-10-35.png)

*Figura 10.35* Para el ejemplo 10.13.

**Solución:**

Primero se convierte la función seno en coseno.

$$
\begin{aligned}
8\,\text{sen}(1\,000t + 50^\circ) &= 8\cos(1\,000t + 50^\circ - 90^\circ)\\
&= 8\cos(1\,000t - 40^\circ)
\end{aligned}
$$

La frecuencia $f$ se obtiene de $\omega$ como

$$
f = \frac{\omega}{2\pi} = \frac{1\,000}{2\pi} = 159.155\,\text{Hz}
$$

El esquema del circuito se muestra en la figura 10.36. Obsérvese que la fuente de corriente controlada por la corriente F1 está conectada de manera que su corriente fluya del nodo 0 al nodo 3 de conformidad con el circuito original, en la figura 10.35. Puesto que sólo interesan la magnitud y fase de $v_o$ e $i_o$, se fijan los atributos de IPRINT y VPRINT1 en *AC* = *yes*, *MAG* = *yes*, *PHASE* = *yes*. Como se trata de un análisis de frecuencia única, se selecciona **Analysis/Setup/AC Sweep** y se introduce *Total Pts* = 1, *Start Freq* = 159.155 y *Final Freq* = 159.155. Tras guardar el esquema, se simula seleccionando **Analysis/Simulate**. El archivo de salida incluye la frecuencia de fuente además de los atributos controlados por los seudocomponentes IPRINT y VPRINT1,

```text
FREQ        IM(V_PRINT3)   IP(V_PRINT3)
1.592E+02   3.264E-03      -3.743E+01

FREQ        VM(3)          VP(3)
1.592E+02   1.550E+00      -9.518E+01
```

<!-- p. 434 (PDF 462) -->

![Esquema en PSpice del circuito de la figura 10.35: fuente V con ACMAG=8 y ACPHASE=-40, R1 de 4k, L1 de 50mH, C1 de 2u, fuente de corriente controlada F1 con GAIN=0.5, R2 de 2k y los seudocomponentes IPRINT y VPRINT1.](img/cap10/fig-10-36.png)

*Figura 10.36* Esquema del circuito de la figura 10.35.

De este archivo de salida se obtiene

$$
\mathbf{V}_o = 1.55\angle -95.18^\circ\,\text{V}, \qquad \mathbf{I}_o = 3.264\angle -37.43^\circ\,\text{mA}
$$

los cuales son los fasores para

$$
v_o = 1.55\cos(1\,000t - 95.18^\circ) = 1.55\,\text{sen}(1\,000t - 5.18^\circ)\,\text{V}
$$

e

$$
i_o = 3.264\cos(1\,000t - 37.43^\circ)\,\text{mA}
$$

#### Problema de práctica 10.13

Use *PSpice* para obtener $v_o$ e $i_o$ en el circuito de la figura 10.37.

![Circuito del problema de práctica 10.13: fuente de 10 cos 3 000t A, 2 kΩ, capacitor de 1 μF, bobina de 2 H, resistor de 1 kΩ con la tensión v_o, 3 kΩ con la corriente i_o y fuente dependiente de tensión 2v_o.](img/cap10/fig-10-37.png)

*Figura 10.37* Para el problema de práctica 10.13.

**Respuesta:** $0.2682\cos(3\,000t - 154.6^\circ)\,\text{V}$, $0.544\cos(3\,000t - 55.12^\circ)\,\text{mA}$.

#### Ejemplo 10.14

Halle $\mathbf{V}_1$ y $\mathbf{V}_2$ en el circuito de la figura 10.38.

**Solución:**

1. **Definir.** En su forma presente, el problema está claramente enunciado. ¡Cabe insistir en que el tiempo dedicado a este paso ahorrará mucho tiempo y esfuerzo después! Algo que podría causar un problema es que, en ausencia de referencias sobre este problema, se tendría que preguntar al individuo asignador del problema dónde localizarlas. De no poder hacerlo, se tendría que deducir su ubicación y después formular claramente lo que se hizo y por qué.

   <!-- p. 435 (PDF 463) -->

   ![Circuito del ejemplo 10.14: fuente de 3∠0° A, 1 Ω, −j1 Ω con la tensión V_x, rama de 2 Ω y j2 Ω entre V1 y V2 en paralelo con −j2 y con la fuente dependiente 0.2V_x, −j1 Ω, j2 Ω, 2 Ω y fuente de 18∠30° V.](img/cap10/fig-10-38.png)

   *Figura 10.38* Para el ejemplo 10.14.

2. **Presentar.** El circuito dado es un circuito en el dominio de frecuencia y las tensiones de nodo desconocidas $\mathbf{V}_1$ y $\mathbf{V}_2$ también son valores en el dominio de frecuencia. Evidentemente, se necesita un proceso para determinar esas incógnitas que opere por entero en el dominio de frecuencia.
3. **Alternativas.** Hay dos técnicas alternas de resolución directa fáciles de usar. Se puede aplicar un método directo de análisis nodal o usar *PSpice*. Como este ejemplo se encuentra en una sección dedicada al uso de *PSpice* para la resolución de problemas, se empleará *PSpice* para hallar $\mathbf{V}_1$ y $\mathbf{V}_2$. Luego se puede aplicar el análisis nodal para comprobar la respuesta.
4. **Intentar.** El circuito de la figura 10.35 está en el dominio del tiempo, mientras que el de la figura 10.38 está en el dominio de frecuencia. Como no se proporcionó una frecuencia particular y *PSpice* requiere especificarla, se selecciona una frecuencia adecuada con las impedancias seleccionadas. Por ejemplo, si se selecciona $\omega = 1\,\text{rad/s}$, la frecuencia correspondiente es $f = \omega/2\pi = 0.15916\,\text{Hz}$. Se obtienen los valores de la capacitancia $(C = 1/\omega X_C)$ y las inductancias $(L = X_L/\omega)$. La realización de estos cambios produce el esquema de la figura 10.39. Para facilitar la conexión, se intercambia la posición de la fuente de corriente controlada por tensión G1 y la impedancia $2 + j2\,\Omega$. Adviértase que la corriente de G1 fluye del nodo 1 al nodo 3, en tanto que la tensión controladora ocurre a través del capacitor C2, como se requirió en la figura 10.38. Los atributos de los seudocomponentes VPRINT1 se fijan como se muestra en la figura 10.39. Como se trata de un análisis de frecuencia única, se selecciona **Analysis/Setup/AC Sweep** y se introduce *Total Pts* = 1, *Start Freq* = 0.159155 y *Final Freq* = 0.159155. Tras guardar el esquema, se selecciona **Analysis/Simulate** para simular el circuito. Una vez hecho esto, el archivo de salida incluye

   ![Esquema en PSpice del circuito de la figura 10.38: fuente I1 con ACMAG=3A, R1 de 1, C2 de 1C, R2 de 2, L1 de 2H, C1 de 0.5C, fuente de corriente controlada por tensión G1 con GAIN=0.2, C3 de 1C, L2 de 2H, R3 de 2, fuente V1 con ACMAG=18V y ACPHASE=30, y dos seudocomponentes VPRINT1.](img/cap10/fig-10-39.png)

   *Figura 10.39* Esquema del circuito de la figura 10.38.

   <!-- p. 436 (PDF 464) -->

   ```text
   FREQ        VM(1)       VP(1)
   1.592E-01   2.708E+00   -5.673E+01

   FREQ        VM(3)       VP(3)
   1.592E-01   4.468E+00   -1.026E+02
   ```

   de lo que se obtiene

   $$
   \boldsymbol{\mathbf{V}_1 = 2.708\angle -56.74^\circ\,\text{V}} \qquad \text{y} \qquad \boldsymbol{\mathbf{V}_2 = 6.911\angle -80.72^\circ\,\text{V}}
   $$

5. **Evaluar.** Una de las lecciones más importantes por aprender es que cuando se usan programas como *PSpice* se debe validar la respuesta de todas maneras. Son muchos los riesgos de cometer un error, incluido el encuentro con una falla desconocida de *PSpice* que genere resultados incorrectos.

   Así que, ¿cómo se puede validar esta solución? Obviamente, se puede repetir el problema entero con análisis nodal, y quizá usando *MATLAB*, para ver si se obtiene los mismos resultados. Aquí se seguirá otro método: escribir las ecuaciones nodales y sustituir las respuestas obtenidas en la solución en *PSpice*, para ver si las ecuaciones nodales se satisfacen.

   Las ecuaciones nodales de este circuito se dan a continuación. Adviértase que se ha sustituido $\mathbf{V}_1 = \mathbf{V}_x$ en la fuente dependiente.

   $$
   \begin{aligned}
   -3 + \frac{\mathbf{V}_1 - 0}{1} + \frac{\mathbf{V}_1 - 0}{-j1} + \frac{\mathbf{V}_1 - \mathbf{V}_2}{2 + j2} + 0.2\mathbf{V}_1 + \frac{\mathbf{V}_1 - \mathbf{V}_2}{-j2} &= 0\\
   (1 + j + 0.25 - j0.25 + 0.2 + j0.5)\mathbf{V}_1 &\\
   - (0.25 - j0.25 + j0.5)\mathbf{V}_2 &= 3\\
   (1.45 + j1.25)\mathbf{V}_1 - (0.25 + j0.25)\mathbf{V}_2 &= 3\\
   1.9144\angle 40.76^\circ\,\mathbf{V}_1 - 0.3536\angle 45^\circ\,\mathbf{V}_2 &= 3
   \end{aligned}
   $$

   Ahora, para comprobar la respuesta se sustituyen en esto las respuestas de *PSpice*.

   $$
   \begin{aligned}
   &1.9144\angle 40.76^\circ \times 2.708\angle -56.74^\circ - 0.3536\angle 45^\circ \times 6.911\angle -80.72^\circ\\
   &\qquad = 5.184\angle -15.98^\circ - 2.444\angle -35.72^\circ\\
   &\qquad = 4.984 - j1.4272 - 1.9842 + j1.4269\\
   &\qquad = 3 - j0.0003 \qquad \text{[La respuesta se comprueba]}
   \end{aligned}
   $$

6. **¿Satisfactorio?** Aunque sólo se emplea la ecuación del nodo 1 para comprobar la respuesta, esto es más que satisfactorio para validar la respuesta de la solución en *PSpice*. Ahora se puede presentar el trabajo como una solución del problema.

<!-- p. 437 (PDF 465) -->

#### Problema de práctica 10.14

Obtenga $\mathbf{V}_x$ e $\mathbf{I}_x$ en el circuito que se presenta en la figura 10.40.

![Circuito del problema de práctica 10.14: fuente de 4∠60° A, 2 Ω con la corriente I_x, 1 Ω, j2 Ω, nodo V_x con −j1 Ω a tierra, j2 Ω, 1 Ω, fuente de 12∠0° V, −j0.25 y fuente dependiente de tensión 4I_x.](img/cap10/fig-10-40.png)

*Figura 10.40* Para el problema de práctica 10.14.

**Respuesta:** $9.842\angle 44.78^\circ\,\text{V}$, $2.584\angle 158^\circ\,\text{A}$.

## 10.9 †Aplicaciones

Los conceptos aprendidos en este capítulo se aplicarán en capítulos posteriores para calcular potencia eléctrica y determinar la respuesta en frecuencia. También se les emplea en el análisis de circuitos acoplados, circuitos trifásicos, circuitos transistorizados de ca, filtros, osciladores y otros circuitos de ca. En esta sección se aplicarán esos conceptos al desarrollo de dos circuitos prácticos de ca: el multiplicador de capacitancia y los osciladores de onda senoidal.

### 10.9.1 Multiplicador de capacitancia

El circuito amplificador operacional de la figura 10.41 se conoce como *multiplicador de capacitancia*, por razones que serán obvias más adelante. Tal circuito se usa en tecnología de circuitos integrados para producir un múltiplo de una reducida capacitancia física $C$ cuando se necesita una gran capacitancia. El circuito de la figura 10.41 puede servir para multiplicar valores de capacitancia por un factor hasta de 1 000. Por ejemplo, un capacitor de 10 pF puede comportarse como uno de 100 nF.

![Multiplicador de capacitancia: seguidor de tensión A1 y amplificador inversor A2 con R1 y R2, capacitor de retroalimentación C entre la salida V_o y la entrada; impedancia de entrada Z_i vista con la tensión V_i y la corriente I_i.](img/cap10/fig-10-41.png)

*Figura 10.41* Multiplicador de capacitancia.

<!-- p. 438 (PDF 466) -->

En la figura 10.41, el primer amplificador operacional funciona como seguidor de tensión, en tanto que el segundo es un amplificador inversor. El seguidor de tensión aísla la capacitancia formada por el circuito a partir de la carga impuesta por el amplificador inversor. Puesto que no entra corriente a las terminales de entrada del amplificador operacional, la corriente de entrada $\mathbf{I}_i$ fluye a través del capacitor de retroalimentación. Así, en el nodo 1,

$$
\mathbf{I}_i = \frac{\mathbf{V}_i - \mathbf{V}_o}{1/j\omega C} = j\omega C(\mathbf{V}_i - \mathbf{V}_o) \tag{10.3}
$$

La aplicación de la LCK al nodo 2 da como resultado

$$
\frac{\mathbf{V}_i - 0}{R_1} = \frac{0 - \mathbf{V}_o}{R_2}
$$

o sea

$$
\mathbf{V}_o = -\frac{R_2}{R_1}\mathbf{V}_i \tag{10.4}
$$

La sustitución de la ecuación (10.4) en la ecuación (10.3) produce

$$
\mathbf{I}_i = j\omega C\left(1 + \frac{R_2}{R_1}\right)\mathbf{V}_i
$$

o sea

$$
\frac{\mathbf{I}_i}{\mathbf{V}_i} = j\omega\left(1 + \frac{R_2}{R_1}\right)C \tag{10.5}
$$

La impedancia de entrada es

$$
\mathbf{Z}_i = \frac{\mathbf{V}_i}{\mathbf{I}_i} = \frac{1}{j\omega C_\text{eq}} \tag{10.6}
$$

donde

$$
C_\text{eq} = \left(1 + \frac{R_2}{R_1}\right)C \tag{10.7}
$$

Así, mediante una adecuada selección de los valores de $R_1$ y $R_2$, puede lograrse que el circuito de amplificador operacional de la figura 10.41 produzca una capacitancia efectiva entre la terminal de entrada y tierra, la cual es un múltiplo de la capacitancia física $C$. El tamaño de la capacitancia efectiva está limitado prácticamente por la limitación de la tensión de salida invertida. De este modo, a mayor multiplicación de la capacitancia, menor tensión de entrada permisible, para evitar que los amplificadores operacionales lleguen a la saturación.

Un circuito similar con amplificador operacional puede diseñarse para simular inductancia. (Véase el problema 10.89.) También existe una configuración de circuito de amplificador operacional para producir un multiplicador de resistencia.

#### Ejemplo 10.15

Calcule $C_\text{eq}$ en la figura 10.41 cuando $R_1 = 10\,\text{k}\Omega$, $R_2 = 1\,\text{M}\Omega$ y $C = 1\,\text{nF}$.

**Solución:**

A partir de la ecuación (10.7),

$$
C_\text{eq} = \left(1 + \frac{R_2}{R_1}\right)C = \left(1 + \frac{1 \times 10^6}{10 \times 10^3}\right)1\,\text{nF} = 101\,\text{nF}
$$

<!-- p. 439 (PDF 467) -->

#### Problema de práctica 10.15

Determine la capacitancia equivalente del circuito amplificador operacional de la figura 10.41 si $R_1 = 10\,\text{k}\Omega$, $R_2 = 10\,\text{M}\Omega$ y $C = 10\,\text{nF}$.

**Respuesta:** $10\,\mu\text{F}$.

### 10.9.2 Osciladores

Se sabe que la cd se produce con baterías. Pero, ¿cómo se produce ca? Un medio para hacerlo es el empleo de *osciladores*, los cuales son circuitos que convierten cd en ca.

> **Un oscilador es un circuito que produce una forma de onda de ca como salida cuando se le alimenta con una entrada de cd.**

La única fuente externa que necesita un oscilador es el suministro de potencia de cd. Irónicamente, el suministro de potencia de cd suele obtenerse convirtiendo la ca provista por la compañía suministradora de energía eléctrica en cd. Luego de librar la molestia de la conversión, cabría preguntar por qué se debe usar el oscilador para convertir la cd nuevamente en ca. El problema es que la ca provista por la compañía suministradora opera a una frecuencia prestablecida de 60 Hz en Estados Unidos (50 Hz en otras naciones), mientras que muchas aplicaciones como circuitos electrónicos, sistemas de comunicación y dispositivos de microondas requieren frecuencias internamente generadas que van de 0 a 10 GHz o más. Los osciladores sirven para generar esas frecuencias.

> **Nota:** Esto corresponde a $\omega = 2\pi f = 377\,\text{rad/s}$.

Para que los osciladores de onda senoidal sostengan sus oscilaciones, deben satisfacer los *criterios de Barkhausen*:

1. La ganancia total del oscilador debe ser unitaria o mayor. Por lo tanto, las pérdidas deben compensarse con un dispositivo de amplificación.
2. El desplazamiento de fase total (de la entrada a la salida y de nuevo a la entrada) debe ser de cero.

Hay tres tipos comunes de osciladores de onda senoidal: el de desplazamiento de fase, el $T$ gemelo y el puente de Wien. Aquí sólo se considera el oscilador de puente de Wien.

El *oscilador de puente de Wien* es de amplio uso en la generación de senoides en la gama de frecuencia inferior a 1 MHz. Es un circuito de amplificador operacional $RC$ con apenas unos cuantos componentes, fácil de ajustar y diseñar. Como se observa en la figura 10.42, este oscilador consta en esencia de un amplificador no inversor con dos trayectorias de retroalimentación: la trayectoria de retroalimentación positiva a la entrada no inversora crea oscilaciones, mientras que la trayectoria de retroalimentación negativa a la entrada inversora controla la ganancia. Si se definen las impedancias de las combinaciones $RC$ en serie y en paralelo como $\mathbf{Z}_s$ y $\mathbf{Z}_p$, entonces

$$
\mathbf{Z}_s = R_1 + \frac{1}{j\omega C_1} = R_1 - \frac{j}{\omega C_1} \tag{10.8}
$$

$$
\mathbf{Z}_p = R_2 \parallel \frac{1}{j\omega C_2} = \frac{R_2}{1 + j\omega R_2C_2} \tag{10.9}
$$

![Oscilador de puente de Wien: amplificador no inversor con Rf y Rg en la trayectoria de retroalimentación negativa que controla la ganancia, y R1, C1 en serie y R2, C2 en paralelo en la trayectoria de retroalimentación positiva que crea las oscilaciones; tensiones v_o y v_2.](img/cap10/fig-10-42.png)

*Figura 10.42* Oscilador de puente de Wien.

La razón de retroalimentación es

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{\mathbf{Z}_p}{\mathbf{Z}_s + \mathbf{Z}_p} \tag{10.10}
$$

<!-- p. 440 (PDF 468) -->

La sustitución de las ecuaciones (10.8) y (10.9) en la ecuación (10.10) produce

$$
\begin{aligned}
\frac{\mathbf{V}_2}{\mathbf{V}_o} &= \frac{R_2}{R_2 + \left(R_1 - \dfrac{j}{\omega C_1}\right)(1 + j\omega R_2C_2)}\\
&= \frac{\omega R_2C_1}{\omega(R_2C_1 + R_1C_1 + R_2C_2) + j(\omega^2R_1C_1R_2C_2 - 1)}
\end{aligned} \tag{10.11}
$$

Para satisfacer el segundo criterio de Barkhausen, $\mathbf{V}_2$ debe estar en fase con $\mathbf{V}_o$, lo que implica que la razón de la ecuación (10.11) debe ser puramente real. Así, la parte imaginaria debe ser de cero. La fijación de la parte imaginaria en cero produce la frecuencia de oscilación $\omega_o$ como

$$
\omega_o^2R_1C_1R_2C_2 - 1 = 0
$$

o sea

$$
\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}} \tag{10.12}
$$

En la mayoría de las aplicaciones prácticas, $R_1 = R_2 = R$ y $C_1 = C_2 = C$, de modo que

$$
\omega_o = \frac{1}{RC} = 2\pi f_o \tag{10.13}
$$

o sea

$$
f_o = \frac{1}{2\pi RC} \tag{10.14}
$$

La sustitución de la ecuación (10.13) y $R_1 = R_2 = R$, $C_1 = C_2 = C$ en la ecuación (10.11) deriva en

$$
\frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{1}{3} \tag{10.15}
$$

Así, para satisfacer el primer criterio de Barkhausen, el amplificador operacional debe compensar mediante el suministro de una ganancia de 3 o mayor a fin de que la ganancia total sea al menos de 1, o la unidad. Recuérdese que en el caso de un amplificador no inversor,

$$
\frac{\mathbf{V}_o}{\mathbf{V}_2} = 1 + \frac{R_f}{R_g} = 3 \tag{10.16}
$$

o sea

$$
R_f = 2R_g \tag{10.17}
$$

Debido al retraso inherente causado por el amplificador operacional, los osciladores de puente de Wien están limitados a operar en la gama de frecuencia de 1 MHz o menos.

#### Ejemplo 10.16

Diseñe un circuito de puente de Wien que oscile a 100 kHz.

**Solución:**

Usando la ecuación (10.14), se obtiene la constante de tiempo del circuito como

$$
RC = \frac{1}{2\pi f_o} = \frac{1}{2\pi \times 100 \times 10^3} = 1.59 \times 10^{-6} \tag{10.16.1}
$$

Si se selecciona $R = 10\,\text{k}\Omega$, después se puede seleccionar $C = 159\,\text{pF}$ para satisfacer la ecuación (10.16.1). Puesto que la ganancia debe ser de 3, $R_f/R_g = 2$. Se podría seleccionar $R_f = 20\,\text{k}\Omega$ mientras que $R_g = 10\,\text{k}\Omega$.

<!-- p. 441 (PDF 469) -->

#### Problema de práctica 10.16

En el circuito oscilador de puente de Wien de la figura 10.42, sean $R_1 = R_2 = 2.5\,\text{k}\Omega$, $C_1 = C_2 = 1\,\text{nF}$. Determine la frecuencia $f_o$ del oscilador.

**Respuesta:** 63.66 kHz.

## 10.10 Resumen

1. Se aplicó el análisis nodal y de lazo a los circuitos de ca aplicando la LCK y la LTK a la forma fasorial de los circuitos.
2. Al determinar la respuesta en estado estable de un circuito que tiene fuentes independientes con diferentes frecuencias, cada fuente independiente *debe* considerarse por separado. El método más natural para analizar tales circuitos es aplicar el teorema de superposición. Un circuito fasorial particular por cada frecuencia *debe* resolverse en forma independiente, y la respuesta correspondiente debe obtenerse en el dominio del tiempo. La respuesta total es la suma de las respuestas en el dominio del tiempo de todos los circuitos fasoriales individuales.
3. El concepto de transformación de fuente también es aplicable en el dominio de frecuencia.
4. El equivalente de Thevenin de un circuito de ca consta de una fuente de tensión $\mathbf{V}_\text{Th}$ en serie con la impedancia de Thevenin $\mathbf{Z}_\text{Th}$.
5. El equivalente de Norton de un circuito de ca consta de una fuente de corriente $\mathbf{I}_N$ en paralelo con la impedancia de Norton $\mathbf{Z}_N\ (=\mathbf{Z}_\text{Th})$.
6. *PSpice* es una herramienta simple y eficaz para la solución de problemas de circuitos de ca. Evita la tediosa tarea de trabajar con los números complejos implicados en el análisis en estado estable.
7. El multiplicador de capacitancia y el oscilador de ca son dos aplicaciones usuales de los conceptos presentados en este capítulo. Un multiplicador de capacitancia es un circuito de amplificador operacional que se utiliza para producir un múltiplo de una capacitancia física. Un oscilador es un dispositivo que se vale de una entrada de cd para generar una salida de ca.

## Preguntas de repaso

**10.1** La tensión $\mathbf{V}_o$ a través del capacitor de la figura 10.43 es:

- *a*) $5\angle 0^\circ\,\text{V}$
- *b*) $7.071\angle 45^\circ\,\text{V}$
- *c*) $7.071\angle -45^\circ\,\text{V}$
- *d*) $5\angle -45^\circ\,\text{V}$

![Circuito de la pregunta de repaso 10.1: fuente de 10∠0° V, resistor de 1 Ω y capacitor de −j1 Ω con la tensión V_o.](img/cap10/fig-10-43.png)

*Figura 10.43* Para la pregunta de repaso 10.1.

**10.2** El valor de la corriente $\mathbf{I}_o$ en el circuito de la figura 10.44 es:

- *a*) $4\angle 0^\circ\,\text{A}$
- *b*) $2.4\angle -90^\circ\,\text{A}$
- *c*) $0.6\angle 0^\circ\,\text{A}$
- *d*) $-1\,\text{A}$

![Circuito de la pregunta de repaso 10.2: fuente de 3∠0° A en paralelo con j8 Ω y −j2 Ω; corriente I_o en el capacitor.](img/cap10/fig-10-44.png)

*Figura 10.44* Para la pregunta de repaso 10.2.

<!-- p. 442 (PDF 470) -->

**10.3** Aplicando el análisis nodal, el valor de $\mathbf{V}_o$ en el circuito de la figura 10.45 es de:

- *a*) $-24\,\text{V}$
- *b*) $-8\,\text{V}$
- *c*) $8\,\text{V}$
- *d*) $24\,\text{V}$

![Circuito de la pregunta de repaso 10.3: j6 Ω, fuente de 4∠90° A y −j3 Ω en paralelo; tensión de nodo V_o.](img/cap10/fig-10-45.png)

*Figura 10.45* Para la pregunta de repaso 10.3.

**10.4** En el circuito de la figura 10.46, la corriente $i(t)$ es:

- *a*) $10\cos t$ A
- *b*) $10\,\text{sen}\,t$ A
- *c*) $5\cos t$ A
- *d*) $5\,\text{sen}\,t$ A
- *e*) $4.472\cos(t - 63.43^\circ)$ A

![Circuito de la pregunta de repaso 10.4: fuente de 10 cos t V en serie con bobina de 1 H, capacitor de 1 F y resistor de 1 Ω; corriente de lazo i(t).](img/cap10/fig-10-46.png)

*Figura 10.46* Para la pregunta de repaso 10.4.

**10.5** Remítase al circuito de la figura 10.47 y observe que las dos fuentes no tienen la misma frecuencia. La corriente $i_x(t)$ puede obtenerse por:

- *a*) transformación de fuente
- *b*) el teorema de superposición
- *c*) *PSpice*

![Circuito de la pregunta de repaso 10.5: fuente de sen 2t V, bobina de 1 H, capacitor de 1 F con la corriente i_x, resistor de 1 Ω y fuente de sen 10t V.](img/cap10/fig-10-47.png)

*Figura 10.47* Para la pregunta de repaso 10.5.

**10.6** En relación con el circuito de la figura 10.48, la impedancia de Thevenin en las terminales *a-b* es de:

- *a*) $1\,\Omega$
- *b*) $0.5 - j0.5\,\Omega$
- *c*) $0.5 + j0.5\,\Omega$
- *d*) $1 + j2\,\Omega$
- *e*) $1 - j2\,\Omega$

![Circuito de las preguntas de repaso 10.6 y 10.7: fuente de 5 cos t V, resistor de 1 Ω, capacitor de 1 F y bobina de 1 H hacia las terminales a y b.](img/cap10/fig-10-48.png)

*Figura 10.48* Para las preguntas de repaso 10.6 y 10.7.

**10.7** En el circuito de la figura 10.48, la tensión de Thevenin en las terminales *a-b* es:

- *a*) $3.535\angle -45^\circ\,\text{V}$
- *b*) $3.535\angle 45^\circ\,\text{V}$
- *c*) $7.071\angle -45^\circ\,\text{V}$
- *d*) $7.071\angle 45^\circ\,\text{V}$

**10.8** Remítase al circuito de la figura 10.49. La impedancia equivalente de Norton en las terminales *a-b* es:

- *a*) $-j4\,\Omega$
- *b*) $-j2\,\Omega$
- *c*) $j2\,\Omega$
- *d*) $j4\,\Omega$

![Circuito de las preguntas de repaso 10.8 y 10.9: fuente de 6∠0° V, capacitor de −j2 Ω y bobina de j4 Ω hacia las terminales a y b.](img/cap10/fig-10-49.png)

*Figura 10.49* Para las preguntas de repaso 10.8 y 10.9.

**10.9** La corriente de Norton en las terminales *a-b* del circuito de la figura 10.49 es:

- *a*) $1\angle 0^\circ\,\text{A}$
- *b*) $1.5\angle -90^\circ\,\text{A}$
- *c*) $1.5\angle 90^\circ\,\text{A}$
- *d*) $3\angle 90^\circ\,\text{A}$

**10.10** *PSpice* puede manejar un circuito con dos fuentes independientes de diferentes frecuencias.

- *a*) Cierto
- *b*) Falso

*Respuestas:* 10.1*c*, 10.2*a*, 10.3*d*, 10.4*a*, 10.5*b*, 10.6*c*, 10.7*a*, 10.8*a*, 10.9*d*, 10.10*b*.

<!-- p. 443 (PDF 471) -->

## Problemas

### Sección 10.2 Análisis nodal

**10.1** Determine $i$ en el circuito de la figura 10.50.

![Circuito del problema 10.1: fuente de 2 cos 10t V, resistor de 1 Ω con la corriente i, capacitor de 1 F, bobina de 1 H y resistor de 1 Ω.](img/cap10/fig-10-50.png)

*Figura 10.50* Para el problema 10.1.

**10.2** Determine $\mathbf{V}_o$ en la figura 10.51 aplicando el análisis nodal.

![Circuito del problema 10.2: fuente de 4∠0° V, 2 Ω, −j5 Ω y j4 Ω con la tensión V_o.](img/cap10/fig-10-51.png)

*Figura 10.51* Para el problema 10.2.

**10.3** Determine $v_o$ en el circuito de la figura 10.52.

![Circuito del problema 10.3: fuente de 16 sen 4t V, 4 Ω, capacitor de 1/12 F, resistor de 1 Ω con la tensión v_o, fuente de corriente de 2 cos 4t A, bobina de 2 H y 6 Ω.](img/cap10/fig-10-52.png)

*Figura 10.52* Para el problema 10.3.

**10.4** Determine $i_1$ en el circuito de la figura 10.53.

![Circuito del problema 10.4: fuente de 50 cos 10³t V, 2 kΩ con la corriente i_1, bobina de 0.5 H, capacitor de 2 μF y fuente dependiente de tensión 30i_1.](img/cap10/fig-10-53.png)

*Figura 10.53* Para el problema 10.4.

**10.5** Halle $i_o$ en el circuito de la figura 10.54. [PS]

![Circuito del problema 10.5: fuente de 25 cos(4 × 10³t) V, 2 kΩ con la corriente i_o, bobina de 0.25 H, capacitor de 2 μF y fuente dependiente de tensión 10i_o.](img/cap10/fig-10-54.png)

*Figura 10.54* Para el problema 10.5.

**10.6** Determine $\mathbf{V}_x$ en la figura 10.55.

![Circuito del problema 10.6: fuente dependiente de tensión 4V_x, 20 Ω, fuente de corriente de 3∠0° A, j10 Ω y 20 Ω con la tensión V_x.](img/cap10/fig-10-55.png)

*Figura 10.55* Para el problema 10.6.

**10.7** Aplique el análisis nodal para hallar $\mathbf{V}$ en el circuito de la figura 10.56.

![Circuito del problema 10.7: fuente de 120∠−15° V, 40 Ω, j20 Ω, fuente de corriente de 6∠30° A, −j30 Ω y 50 Ω; tensión de nodo V.](img/cap10/fig-10-56.png)

*Figura 10.56* Para el problema 10.7.

**10.8** Aplique el análisis nodal para hallar la corriente $i_o$ en el circuito de la figura 10.57. Sea $i_s = 6\cos(200t + 15^\circ)$ A. [PS] [ML]

![Circuito del problema 10.8: fuente de corriente i_s, 20 Ω, capacitor de 50 μF con la tensión v_o, 40 Ω con la corriente i_o, bobina de 100 mH y fuente dependiente de corriente 0.1 v_o.](img/cap10/fig-10-57.png)

*Figura 10.57* Para el problema 10.8.

**10.9** Aplique el análisis nodal para hallar $v_o$ en el circuito de la figura 10.58. [PS] [ML]

![Circuito del problema 10.9: fuente de 10 cos 10³t V, 20 Ω, 20 Ω con la corriente i_o, capacitor de 50 μF, fuente dependiente de corriente 4i_o, bobina de 10 mH y 30 Ω con la tensión v_o.](img/cap10/fig-10-58.png)

*Figura 10.58* Para el problema 10.9.

<!-- p. 444 (PDF 472) -->

**10.10** Aplique el análisis nodal para hallar $v_o$ en el circuito de la figura 10.59. Sea $\omega = 2\,\text{krad/s}$. [PS] [ML]

![Circuito del problema 10.10: fuente de 36 sen ωt A, 2 kΩ, bobina de 50 mH con la tensión v_x, capacitor de 2 μF, fuente dependiente de corriente 0.1 v_x y 4 kΩ con la tensión v_o.](img/cap10/fig-10-59.png)

*Figura 10.59* Para el problema 10.10.

**10.11** Aplique el análisis nodal al circuito de la figura 10.60 y determine $\mathbf{I}_o$. [PS] [ML]

![Circuito del problema 10.11: fuente de 4∠0° V, −j5 Ω con la corriente I_o, dos resistores de 2 Ω, fuente dependiente de corriente 2I_o y j8 Ω.](img/cap10/fig-10-60.png)

*Figura 10.60* Para el problema 10.11.

**10.12** Mediante el análisis nodal, halle $i_o$ en el circuito de la figura 10.61. [PS] [ML]

![Circuito del problema 10.12: fuente de 20 sen 1 000t A, 20 Ω, 10 Ω, fuente dependiente de corriente 2i_o, capacitor de 50 μF y bobina de 10 mH con la corriente i_o.](img/cap10/fig-10-61.png)

*Figura 10.61* Para el problema 10.12.

**10.13** Determine $\mathbf{V}_x$ en el circuito de la figura 10.62 aplicando el método de su elección. [PS] [ML]

![Circuito del problema 10.13: fuente de 40∠30° V, −j2 Ω, 3 Ω con la tensión V_x, 8 Ω, j6 Ω, 10 Ω y fuente de corriente de 5∠0° A.](img/cap10/fig-10-62.png)

*Figura 10.62* Para el problema 10.13.

**10.14** Calcule la tensión en los nodos 1 y 2 del circuito de la figura 10.63 aplicando el análisis nodal. [PS] [ML]

![Circuito del problema 10.14: nodos 1 y 2 unidos por j4 Ω y por una fuente de 20∠30° A; a tierra −j2 Ω y 10 Ω desde el nodo 1, j2 Ω y −j5 Ω desde el nodo 2.](img/cap10/fig-10-63.png)

*Figura 10.63* Para el problema 10.14.

**10.15** Determine la corriente $\mathbf{I}$ en el circuito de la figura 10.64 aplicando el análisis nodal. [PS] [ML]

![Circuito del problema 10.15: fuente de 20∠−90° V, 2 Ω, −j2 Ω con la corriente I, j1 Ω, fuente de 5∠0° A, fuente dependiente de corriente 2I y 4 Ω.](img/cap10/fig-10-64.png)

*Figura 10.64* Para el problema 10.15.

**10.16** Aplique el análisis nodal para hallar $\mathbf{V}_x$ en el circuito que se muestra en la figura 10.65. [PS] [ML]

![Circuito del problema 10.16: fuente de 2∠0° A, 5 Ω, j4 Ω con la tensión V_x, −j3 Ω y fuente de 3∠45° A.](img/cap10/fig-10-65.png)

*Figura 10.65* Para el problema 10.16.

**10.17** Mediante el análisis nodal, obtenga la corriente $\mathbf{I}_o$ en el circuito de la figura 10.66. [PS] [ML]

![Circuito del problema 10.17: fuente de 100∠20° V, j4 Ω, 3 Ω, 2 Ω con la corriente I_o, 1 Ω y −j2 Ω.](img/cap10/fig-10-66.png)

*Figura 10.66* Para el problema 10.17.

<!-- p. 445 (PDF 473) -->

**10.18** Aplique el análisis nodal para obtener $\mathbf{V}_o$ en el circuito de la figura 10.67, abajo. [PS] [ML]

![Circuito del problema 10.18: fuente de 4∠45° A, 2 Ω con la tensión V_x, 8 Ω, j6 Ω, fuente dependiente de corriente 2V_x, −j1 Ω, 4 Ω, j5 Ω y −j2 Ω con la tensión V_o.](img/cap10/fig-10-67.png)

*Figura 10.67* Para el problema 10.18.

**10.19** Obtenga $\mathbf{V}_o$ en la figura 10.68 aplicando el análisis nodal. [PS] [ML]

![Circuito del problema 10.19: 2 Ω con la tensión V_o, fuente de 12∠0° V, j2 Ω, 4 Ω, −j4 Ω y fuente dependiente de corriente 0.2V_o.](img/cap10/fig-10-68.png)

*Figura 10.68* Para el problema 10.19.

**10.20** Remítase a la figura 10.69. Si $v_s(t) = V_m\,\text{sen}\,\omega t$ y $v_o(t) = A\,\text{sen}(\omega t + \phi)$, derive las expresiones de $A$ y $\phi$.

![Circuito del problema 10.20: fuente v_s(t), resistor R y L y C en paralelo con la tensión v_o(t).](img/cap10/fig-10-69.png)

*Figura 10.69* Para el problema 10.20.

**10.21** En relación con cada uno de los circuitos de la figura 10.70, halle $\mathbf{V}_o/\mathbf{V}_i$ para $\omega = 0$, $\omega \to \infty$ y $\omega^2 = 1/LC$.

![Circuitos del problema 10.21: a) R y L en serie con C en derivación a la salida; b) R y C en serie con L en derivación a la salida; entrada V_i y salida V_o.](img/cap10/fig-10-70.png)

*Figura 10.70* Para el problema 10.21.

**10.22** En referencia al circuito de la figura 10.71 determine $\mathbf{V}_o/\mathbf{V}_s$.

![Circuito del problema 10.22: fuente V_s, R1, rama de R2 y L en serie, y C con la tensión V_o.](img/cap10/fig-10-71.png)

*Figura 10.71* Para el problema 10.22.

**10.23** Aplicando el análisis nodal obtenga $\mathbf{V}$ en el circuito de la figura 10.72.

![Circuito del problema 10.23: fuente V_s, R, rama de jωL y 1/jωC en serie, y 1/jωC con la tensión V.](img/cap10/fig-10-72.png)

*Figura 10.72* Para el problema 10.23.

### Sección 10.3 Análisis de lazos

**10.24** Aplique el análisis de lazo para hallar $\mathbf{V}_o$ en el circuito del problema 10.2.

**10.25** Determine $i_o$ en la figura 10.73 aplicando el análisis de lazos. [ML]

![Circuito del problema 10.25: fuente de 10 cos 2t V, 4 Ω, capacitor de 0.25 F con la corriente i_o, bobina de 2 H y fuente de 6 sen 2t V.](img/cap10/fig-10-73.png)

*Figura 10.73* Para el problema 10.25.

<!-- p. 446 (PDF 474) -->

**10.26** Aplique el análisis de lazos para hallar la corriente $i_o$ en el circuito de la figura 10.74.

![Circuito del problema 10.26: fuente de 10 cos 10³t V, 2 kΩ, bobina de 0.4 H con la corriente i_o, capacitor de 1 μF y fuente de 20 sen 10³t V.](img/cap10/fig-10-74.png)

*Figura 10.74* Para el problema 10.26.

**10.27** Aplicando el análisis de lazos, halle $\mathbf{I}_1$ e $\mathbf{I}_2$ en el circuito de la figura 10.75. [ML]

![Circuito del problema 10.27: fuente de 40∠30° V, j10 Ω, −j20 Ω, 40 Ω y fuente de 50∠0° V; corrientes de lazo I1 e I2.](img/cap10/fig-10-75.png)

*Figura 10.75* Para el problema 10.27.

**10.28** En el circuito de la figura 10.76 determine las corrientes de lazo $i_1$ e $i_2$. Sean $v_1 = 10\cos 4t$ **V** y $v_2 = 20\cos(4t - 30^\circ)$ V. [ML]

![Circuito del problema 10.28: fuentes v1 y v2, resistores de 1 Ω, bobinas de 1 H y rama central de 1 F y 1 Ω; corrientes de lazo i1 e i2.](img/cap10/fig-10-76.png)

*Figura 10.76* Para el problema 10.28.

**10.29** Mediante el análisis de lazos, halle $\mathbf{I}_1$ e $\mathbf{I}_2$ en el circuito que se presenta en la figura 10.77. [ML]

![Circuito del problema 10.29: 3 Ω, j4 Ω, rama central de 2 Ω y j1 Ω, fuente de 30∠20° V, 3 Ω, j2 Ω y −j6 Ω; corrientes de lazo I1 e I2.](img/cap10/fig-10-77.png)

*Figura 10.77* Para el problema 10.29.

**10.30** Aplique el análisis de lazos para hallar en el circuito de la figura 10.78. Sean $v_{s1} = 120\cos(100t + 90^\circ)$ V, $v_{s2} = 80\cos 100t$ V. [PS] [ML]

<!-- errata?: falta la incógnita después de "para hallar"; por la figura 10.78 sería v_o. -->

![Circuito del problema 10.30: fuente v_s1, 20 Ω, bobina de 300 mH, 400 mH, capacitor de 50 μF con la tensión v_o, 200 mH, 10 Ω y fuente v_s2.](img/cap10/fig-10-78.png)

*Figura 10.78* Para el problema 10.30.

**10.31** Aplique el análisis de lazos para determinar la corriente $\mathbf{I}_o$ en el circuito de la figura 10.79, abajo. [PS] [ML]

![Circuito del problema 10.31: fuente de 100∠120° V, 80 Ω, −j40 Ω, j60 Ω con la corriente I_o, −j40 Ω, 20 Ω y fuente de 60∠−30° V.](img/cap10/fig-10-79.png)

*Figura 10.79* Para el problema 10.31.

<!-- p. 447 (PDF 475) -->

**10.32** Determine $\mathbf{V}_o$ e $\mathbf{I}_o$ en el circuito de la figura 10.80 aplicando el análisis de mallas. [PS] [ML]

![Circuito del problema 10.32: fuente de 4∠−30° A, 2 Ω con la tensión V_o, j4 Ω, fuente dependiente de tensión 3V_o y −j2 Ω con la corriente I_o.](img/cap10/fig-10-80.png)

*Figura 10.80* Para el problema 10.32.

**10.33** Calcule $\mathbf{I}$ en el problema 10.15 aplicando el análisis de lazos. [PS] [ML]

**10.34** Aplique el análisis de lazos para hallar $\mathbf{I}_o$ en la figura 10.28 (para el ejemplo 10.10). [PS] [ML]

**10.35** Calcule $\mathbf{I}_o$ en la figura 10.30 (para el problema de práctica 10.10) aplicando el análisis de lazos. [PS] [ML]

**10.36** Calcule $\mathbf{V}_o$ en el circuito de la figura 10.81 aplicando el análisis de mallas. [PS] [ML]

![Circuito del problema 10.36: fuente de 4∠90° A, j4 Ω, 2 Ω con la tensión V_o, −j3 Ω, fuente de 12∠0° V, dos resistores de 2 Ω y fuente de 2∠0° A.](img/cap10/fig-10-81.png)

*Figura 10.81* Para el problema 10.36.

**10.37** Aplique el análisis de mallas para hallar las corrientes $\mathbf{I}_1$, $\mathbf{I}_2$ e $\mathbf{I}_3$ en el circuito de la figura 10.82. [PS] [ML]

![Circuito del problema 10.37: fuentes de 120∠−90° V y 120∠−30° V y tres impedancias Z = 80 − j35 Ω; corrientes de malla I1, I2 e I3.](img/cap10/fig-10-82.png)

*Figura 10.82* Para el problema 10.37.

**10.38** Aplicando el análisis de lazos obtenga $\mathbf{I}_o$ en el circuito que aparece en la figura 10.83. [PS] [ML]

![Circuito del problema 10.38: fuente de 2∠0° A, j2 Ω, 1 Ω, 2 Ω, fuente de 4∠0° A, −j4 Ω, fuente de 10∠90° V con la corriente I_o y 1 Ω.](img/cap10/fig-10-83.png)

*Figura 10.83* Para el problema 10.38.

**10.39** Halle $\mathbf{I}_1$, $\mathbf{I}_2$, $\mathbf{I}_3$ e $\mathbf{I}_x$ en el circuito de la figura 10.84. [PS] [ML]

![Circuito del problema 10.39: fuente de 12∠64° V, 20 Ω, −j15 Ω, 10 Ω, j16 Ω, 8 Ω con la corriente I_x y −j25 Ω; corrientes de lazo I1, I2 e I3.](img/cap10/fig-10-84.png)

*Figura 10.84* Para el problema 10.39.

### Sección 10.4 Teorema de superposición

**10.40** Halle $i_o$ en el circuito que se muestra en la figura 10.85 aplicando superposición.

![Circuito del problema 10.40: fuente de 10 cos 4t V, 4 Ω, bobina de 1 H con la corriente i_o, 2 Ω y fuente de 8 V.](img/cap10/fig-10-85.png)

*Figura 10.85* Para el problema 10.40.

**10.41** Halle $v_o$ en el circuito de la figura 10.86 suponiendo que $v_s = 6\cos 2t + 4\,\text{sen}\,4t$ V.

![Circuito del problema 10.41: fuente v_s, capacitor de 0.25 F y resistor de 2 Ω con la tensión v_o.](img/cap10/fig-10-86.png)

*Figura 10.86* Para el problema 10.41.

<!-- p. 448 (PDF 476) -->

**10.42** Determine $\mathbf{I}_o$ en el circuito de la figura 10.87.

![Circuito del problema 10.42: fuente de 20∠0° V, j10 Ω, 50 Ω, 60 Ω con la corriente I_o, −j40 Ω y fuente de 30∠45° V.](img/cap10/fig-10-87.png)

*Figura 10.87* Para el problema 10.42.

**10.43** Aplicando el principio de superposición, halle $i_x$ en el circuito de la figura 10.88.

![Circuito del problema 10.43: fuente de 5 cos(2t + 10°) A, bobina de 4 H, capacitor de 1/8 F, 3 Ω con la corriente i_x y fuente de 10 cos(2t − 60°) V.](img/cap10/fig-10-88.png)

*Figura 10.88* Para el problema 10.43.

**10.44** Aplique el principio de superposición para obtener $v_x$ en el circuito de la figura 10.89. Sean $v_s = 50\,\text{sen}\,2t$ V e $i_s = 12\cos(6t + 10^\circ)$ A.

![Circuito del problema 10.44: fuente de corriente i_s, 16 Ω con la tensión v_x, 20 Ω, bobina de 5 H y fuente v_s.](img/cap10/fig-10-89.png)

*Figura 10.89* Para el problema 10.44.

**10.45** Aplique la superposición para hallar $i(t)$ en el circuito de la figura 10.90.

![Circuito del problema 10.45: fuente de 16 cos(10t + 30°) V, 20 Ω con la corriente i, −j1 Ω, fuente de 6 sen 4t V y bobina de 300 mH.](img/cap10/fig-10-90.png)

*Figura 10.90* Para el problema 10.45.

**10.46** Determine $v_o(t)$ en el circuito de la figura 10.91 aplicando el principio de superposición.

![Circuito del problema 10.46: fuente de 12 cos 3t V, 6 Ω, capacitor de 1/12 F con la tensión v_o, fuente de corriente de 4 sen 2t A, bobina de 2 H y fuente de 10 V.](img/cap10/fig-10-91.png)

*Figura 10.91* Para el problema 10.46.

**10.47** Determine $i_o$ en el circuito de la figura 10.92 aplicando el principio de superposición. [PS] [ML]

![Circuito del problema 10.47: fuente de 10 sen(t − 30°) V, 1 Ω, capacitor de 1/6 F, 2 Ω, fuente de 24 V, fuente de corriente de 2 cos 3t, bobina de 2 H y 4 Ω con la corriente i_o.](img/cap10/fig-10-92.png)

*Figura 10.92* Para el problema 10.47.

**10.48** Halle $i_o$ en el circuito de la figura 10.93 aplicando la superposición. [PS] [ML]

![Circuito del problema 10.48: fuente de 50 cos 2 000t V, capacitor de 20 μF, bobina de 40 mH, 80 Ω, 60 Ω, fuente de corriente de 2 sen 4 000t A, 100 Ω con la corriente i_o y fuente de 24 V.](img/cap10/fig-10-93.png)

*Figura 10.93* Para el problema 10.48.

### Sección 10.5 Transformación de fuentes

**10.49** Aplicando transformación de fuente halle $i$ en el circuito de la figura 10.94.

![Circuito del problema 10.49: 5 Ω, fuente de corriente de 8 sen(200t + 30°) A, 3 Ω con la corriente i, bobina de 5 mH y capacitor de 1 mF.](img/cap10/fig-10-94.png)

*Figura 10.94* Para el problema 10.49.

<!-- p. 449 (PDF 477) -->

**10.50** Use la transformación de fuentes para hallar $v_o$ en el circuito de la figura 10.95.

![Circuito del problema 10.50: fuente de 5 cos 10⁵t V, 20 Ω, capacitor de 0.2 μF, bobina de 0.4 mH y 80 Ω con la tensión v_o.](img/cap10/fig-10-95.png)

*Figura 10.95* Para el problema 10.50.

**10.51** Use la transformación de fuentes para hallar $\mathbf{I}_o$ en el circuito del problema 10.42.

**10.52** Aplique el método de transformación de fuentes para hallar $\mathbf{I}_x$ en el circuito de la figura 10.96. [PS]

![Circuito del problema 10.52: fuente de 60∠0° V, 2 Ω, j4 Ω, 6 Ω, −j2 Ω, rama de 4 Ω y −j3 Ω con la corriente I_x y fuente de 5∠90° A.](img/cap10/fig-10-96.png)

*Figura 10.96* Para el problema 10.52.

**10.53** Use el concepto de transformación de fuentes para hallar $\mathbf{V}_o$ en el circuito de la figura 10.97. [PS]

![Circuito del problema 10.53: fuente de 20∠0° V, 4 Ω, j2 Ω, −j3 Ω, 2 Ω, j4 Ω y −j2 Ω con la tensión V_o.](img/cap10/fig-10-97.png)

*Figura 10.97* Para el problema 10.53.

**10.54** Repita el problema 10.7 usando transformación de fuentes.

### Sección 10.6 Circuitos equivalentes de Thevenin y Norton

**10.55** Halle los circuitos equivalentes de Thevenin y Norton en las terminales *a-b* de cada uno de los circuitos de la figura 10.98.

![Circuito a) del problema 10.55: fuente de 50∠30° V, j20 Ω, −j10 Ω y 10 Ω hacia las terminales a y b.](img/cap10/fig-10-98a.png)

![Circuito b) del problema 10.55: fuente de 4∠0° A, 8 Ω, −j5 Ω y j10 Ω hacia las terminales a y b.](img/cap10/fig-10-98b.png)

*Figura 10.98* Para el problema 10.55.

**10.56** En referencia a cada uno de los circuitos de la figura 10.99, obtenga los circuitos equivalentes de Thevenin y Norton en las terminales *a-b*.

![Circuitos del problema 10.56: a) 6 Ω en serie con j4 Ω en paralelo con −j2 Ω y fuente de 2∠0° A; b) fuente de 120∠45° V, 30 Ω, 60 Ω, j10 Ω y −j5 Ω, con las terminales a y b.](img/cap10/fig-10-99.png)

*Figura 10.99* Para el problema 10.56.

**10.57** Halle los circuitos equivalentes de Thevenin y Norton del circuito que aparece en la figura 10.100.

![Circuito del problema 10.57: fuente de 60∠120° V, 5 Ω, −j10 Ω, j20 Ω y 2 Ω.](img/cap10/fig-10-100.png)

*Figura 10.100* Para el problema 10.57.

**10.58** En relación con el circuito que se presenta en la figura 10.101, halle el circuito equivalente de Thevenin en las terminales *a-b*.

![Circuito del problema 10.58: fuente de 5∠45° A, rama de 8 Ω y −j6 Ω y j10 Ω hacia las terminales a y b.](img/cap10/fig-10-101.png)

*Figura 10.101* Para el problema 10.58.

<!-- p. 450 (PDF 478) -->

**10.59** Calcule la impedancia de salida del circuito que se muestra en la figura 10.102.

![Circuito del problema 10.59: fuente dependiente de corriente 0.2V_o, j40 Ω, −j2 Ω con la tensión V_o y 10 Ω hacia la salida.](img/cap10/fig-10-102.png)

*Figura 10.102* Para el problema 10.59.

**10.60** Halle el equivalente de Thevenin del circuito de la figura 10.103 visto desde: [PS]

- *a*) las terminales *a-b*
- *b*) las terminales *c-d*

![Circuito del problema 10.60: fuente de 20∠0° V, 10 Ω, j5 Ω, −j4 Ω, fuente de 4∠0° A y 4 Ω, con las terminales c, d, a y b.](img/cap10/fig-10-103.png)

*Figura 10.103* Para el problema 10.60.

**10.61** Halle el equivalente de Thevenin en las terminales *a-b* del circuito de la figura 10.104. [PS] [ML]

![Circuito del problema 10.61: fuente de 2∠0° A, −j3 Ω con la corriente I_x, 4 Ω y fuente dependiente de corriente 1.5I_x hacia las terminales a y b.](img/cap10/fig-10-104.png)

*Figura 10.104* Para el problema 10.61.

**10.62** Aplicando el teorema de Thevenin halle $v_o$ en el circuito de la figura 10.105. [PS]

![Circuito del problema 10.62: fuente de 12 cos t V, 4 Ω con la corriente i_o, capacitores de 1/4 F y 1/8 F, bobina de 2 H, fuente dependiente de corriente 3i_o y 2 Ω con la tensión v_o.](img/cap10/fig-10-105.png)

*Figura 10.105* Para el problema 10.62.

**10.63** Obtenga el equivalente de Norton del circuito que se presenta en la figura 10.106 en las terminales *a-b*. [PS]

![Circuito del problema 10.63: fuente de 4 cos(200t + 30°) A, bobina de 10 H, 2 kΩ y capacitor de 5 μF hacia las terminales a y b.](img/cap10/fig-10-106.png)

*Figura 10.106* Para el problema 10.63.

**10.64** En referencia al circuito que se muestra en la figura 10.107, halle el circuito equivalente de Norton en las terminales *a-b*. [PS]

![Circuito del problema 10.64: fuente de 3∠60° A con dos ramas, 60 Ω y j80 Ω, 40 Ω y −j30 Ω; terminales a y b en los puntos medios.](img/cap10/fig-10-107.png)

*Figura 10.107* Para el problema 10.64.

**10.65** Calcule $i_o$ en la figura 10.108 aplicando el teorema de Norton.

![Circuito del problema 10.65: capacitor de 1/4 F, 2 Ω, bobina de 4 H con la corriente i_o, fuente de 5 cos 2t V y capacitor de 1/2 F.](img/cap10/fig-10-108.png)

*Figura 10.108* Para el problema 10.65.

**10.66** En las terminales *a-b* obtenga los circuitos equivalentes de Thevenin y Norton de la red que se presenta en la figura 10.109. Adopte $\omega = 10\,\text{rad/s}$. [PS]

![Circuito del problema 10.66: fuente de 2 sen ωt A, 10 Ω con la tensión v_o, capacitor de 10 mF, fuente de 12 cos ωt V, bobina de 1/2 H y fuente dependiente de corriente 2v_o hacia las terminales a y b.](img/cap10/fig-10-109.png)

*Figura 10.109* Para el problema 10.66.

<!-- p. 451 (PDF 479) -->

**10.67** Halle los circuitos equivalentes de Thevenin y Norton en las terminales *a-b* del circuito de la figura 10.110. [PS] [ML]

![Circuito del problema 10.67: fuente de 60∠45° V que alimenta un puente con 13 Ω, −j5 Ω, 12 Ω, 10 Ω, 8 Ω y j6 Ω; terminales a y b en la diagonal.](img/cap10/fig-10-110.png)

*Figura 10.110* Para el problema 10.67.

**10.68** Halle el equivalente de Thevenin en las terminales *a-b* del circuito de la figura 10.111. [PS] [ML]

![Circuito del problema 10.68: fuente de 6 sen 10t V, 4 Ω con la corriente i_o, fuente dependiente de tensión v_o/3, fuente dependiente de corriente 4i_o, capacitor de 1/20 F y bobina de 1 H con la tensión v_o en las terminales a y b.](img/cap10/fig-10-111.png)

*Figura 10.111* Para el problema 10.68.

### Sección 10.7 Circuitos de ca con amplificadores operacionales

**10.69** En relación con el diferenciador que aparece en la figura 10.112, obtenga $\mathbf{V}_o/\mathbf{V}_s$. Halle $v_o(t)$ cuando $v_s(t) = \mathbf{V}_m\,\text{sen}\,\omega t$ y $\omega = 1/RC$.

![Diferenciador del problema 10.69: fuente v_s, capacitor C a la entrada inversora y resistor R de retroalimentación; salida v_o.](img/cap10/fig-10-112.png)

*Figura 10.112* Para el problema 10.69.

**10.70** El circuito de la figura 10.113 es un integrador con un resistor de retroalimentación. Calcule $v_o(t)$ si $v_s = 2\cos 4 \times 10^4t$ V.

![Integrador del problema 10.70: fuente v_s, resistor de 50 kΩ a la entrada y 100 kΩ en paralelo con 10 nF en la retroalimentación; salida v_o.](img/cap10/fig-10-113.png)

*Figura 10.113* Para el problema 10.70.

**10.71** Halle $v_o$ en el circuito del amplificador operacional de la figura 10.114.

![Circuito del problema 10.71: fuente de 8 cos(2t + 30°) V en la entrada no inversora, 0.5 μF en paralelo con 10 kΩ en la retroalimentación y 2 kΩ a tierra; salida v_o.](img/cap10/fig-10-114.png)

*Figura 10.114* Para el problema 10.71.

**10.72** Calcule $i_o(t)$ en el circuito del amplificador operacional de la figura 10.115 si $v_s = 4\cos 10^4t$ V.

![Circuito del problema 10.72: fuente v_s, 50 kΩ, capacitor de 1 nF a tierra, seguidor de tensión y resistor de 100 kΩ con la corriente i_o.](img/cap10/fig-10-115.png)

*Figura 10.115* Para el problema 10.72.

**10.73** Si la impedancia de entrada se define como $\mathbf{Z}_\text{en} = \mathbf{V}_s/\mathbf{I}_s$, halle la impedancia de entrada del circuito del amplificador operacional de la figura 10.116 cuando $R_1 = 10\,\text{k}\Omega$, $R_2 = 20\,\text{k}\Omega$, $C_1 = 10\,\text{nF}$, $C_2 = 20\,\text{nF}$ y $\omega = 5\,000\,\text{rad/s}$.

![Circuito del problema 10.73: fuente V_s con la corriente I_s, R1, R2, capacitor C2 a tierra, seguidor de tensión con salida V_o y capacitor C1 de retroalimentación; impedancia de entrada Z_en.](img/cap10/fig-10-116.png)

*Figura 10.116* Para el problema 10.73.

<!-- p. 452 (PDF 480) -->

**10.74** Evalúe la ganancia en tensión $\mathbf{A}_v = \mathbf{V}_o/\mathbf{V}_s$ en el circuito de amplificador operacional de la figura 10.117. Halle $\mathbf{A}_v$ en $\omega = 0$, $\omega \to \infty$, $\omega = 1/R_1C_1$ y $\omega = 1/R_2C_2$.

![Circuito del problema 10.74: fuente V_s, R1 y C1 en serie a la entrada inversora, R2 y C2 en serie en la retroalimentación; salida V_o.](img/cap10/fig-10-117.png)

*Figura 10.117* Para el problema 10.74.

**10.75** En el circuito del amplificador operacional de la figura 10.118, halle la ganancia en lazo cerrado y el desplazamiento de fase de la tensión de salida respecto a la tensión de entrada si $C_1 = C_2 = 1\,\text{nF}$, $R_1 = R_2 = 100\,\text{k}\Omega$, $R_3 = 20\,\text{k}\Omega$, $R_4 = 40\,\text{k}\Omega$ y $\omega = 2\,000\,\text{rad/s}$. [PS] [ML]

![Circuito del problema 10.75: fuente v_s, capacitores C1 y C2 en serie, R2 a tierra, R1 de retroalimentación hacia la unión de los capacitores, amplificador no inversor con R3 y R4; salida v_o.](img/cap10/fig-10-118.png)

*Figura 10.118* Para el problema 10.75.

**10.76** Determine $\mathbf{V}_o$ e $\mathbf{I}_o$ en el circuito del amplificador operacional de la figura 10.119. [PS] [ML]

![Circuito del problema 10.76: fuente de 2∠30° V, −j4 kΩ, 10 kΩ, −j2 kΩ a tierra, seguidor de tensión y 20 kΩ de retroalimentación con la corriente I_o; salida V_o.](img/cap10/fig-10-119.png)

*Figura 10.119* Para el problema 10.76.

**10.77** Calcule la ganancia en lazo cerrado $\mathbf{V}_o/\mathbf{V}_s$ del circuito del amplificador operacional de la figura 10.120. [PS] [ML]

![Circuito del problema 10.77: fuente v_s, R1 a la entrada no inversora con C1 a tierra, R3 a la entrada inversora, C2 y R2 en paralelo en la retroalimentación; salida v_o.](img/cap10/fig-10-120.png)

*Figura 10.120* Para el problema 10.77.

**10.78** Determine $v_o(t)$ en el circuito del amplificador operacional de la figura 10.121, abajo. [PS] [ML]

![Circuito del problema 10.78: fuente de 2 sen 400t V, 10 kΩ, 0.25 μF a tierra, 0.5 μF, 10 kΩ a tierra, 20 kΩ de retroalimentación positiva y amplificador no inversor con 40 kΩ y 20 kΩ; salida v_o.](img/cap10/fig-10-121.png)

*Figura 10.121* Para el problema 10.78.

<!-- p. 453 (PDF 481) -->

**10.79** En referencia al circuito del amplificador operacional de la figura 10.122, obtenga $v_o(t)$.

![Circuito del problema 10.79: fuente de 5 cos 10³t V, 10 kΩ, primer amplificador con 20 kΩ y 0.1 μF en paralelo en la retroalimentación, capacitor de 0.2 μF y segundo amplificador con 40 kΩ; salida v_o.](img/cap10/fig-10-122.png)

*Figura 10.122* Para el problema 10.79.

**10.80** Obtenga $v_o(t)$ en el circuito del amplificador operacional de la figura 10.123 si $v_s = 4\cos(1\,000t - 60^\circ)$ V. [PS] [ML]

![Circuito del problema 10.80: fuente v_s, 0.1 μF, primer amplificador con 20 kΩ de retroalimentación, 10 kΩ, segundo amplificador con 0.2 μF de retroalimentación y 50 kΩ de la salida a la entrada del primero; salida v_o.](img/cap10/fig-10-123.png)

*Figura 10.123* Para el problema 10.80.

### Sección 10.8 Análisis de ca con el uso de *PSpice*

**10.81** Use *PSpice* para determinar $\mathbf{V}_o$ en el circuito de la figura 10.124. Suponga que $\omega = 1\,\text{rad/s}$. [PS]

![Circuito del problema 10.81: fuente de 24∠0° V, fuente de 4∠0° A, −j2 Ω, 10 Ω, 30 Ω, j4 Ω, 25 Ω y 40 Ω con la tensión V_o.](img/cap10/fig-10-124.png)

*Figura 10.124* Para el problema 10.81.

**10.82** Resuelva el problema 10.19 usando *PSpice*.

**10.83** Use *PSpice* para hallar $v_o(t)$ en el circuito de la figura 10.125. Sea $i_s = 2\cos(10^3t)$ A.

![Circuito del problema 10.83: fuente de corriente i_s, 2 Ω, 4 Ω, 6 Ω, bobina de 10 mH, 8 Ω y capacitor de 4 μF con la tensión v_o.](img/cap10/fig-10-125.png)

*Figura 10.125* Para el problema 10.83.

**10.84** Obtenga $\mathbf{V}_o$ en el circuito de la figura 10.126 usando *PSpice*.

![Circuito del problema 10.84: fuente de 3∠0° A, −j2 Ω, j4 Ω, 1 Ω con la tensión V_x, fuente dependiente de corriente 2V_x y 2 Ω con la tensión V_o.](img/cap10/fig-10-126.png)

*Figura 10.126* Para el problema 10.84.

**10.85** Use *PSpice* para hallar $\mathbf{V}_o$ en el circuito de la figura 10.127.

![Circuito del problema 10.85: fuente de 2∠0° A, 2 Ω, 1 Ω con la tensión V_x, fuente dependiente de corriente 0.25V_x, −j1 Ω, j1 Ω, 1 Ω con la tensión V_o y 2 Ω.](img/cap10/fig-10-127.png)

*Figura 10.127* Para el problema 10.85.

**10.86** Use *PSpice* para hallar $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_3$ en la red de la figura 10.128.

![Circuito del problema 10.86: fuente de 60∠30° V, dos bobinas de j10 Ω, dos capacitores de −j4 Ω, 8 Ω y fuente de 4∠0° A; nodos V1, V2 y V3.](img/cap10/fig-10-128.png)

*Figura 10.128* Para el problema 10.86.

<!-- p. 454 (PDF 482) -->

**10.87** Determine $\mathbf{V}_1$, $\mathbf{V}_2$ y $\mathbf{V}_3$ en el circuito de la figura 10.129 usando *PSpice*.

![Circuito del problema 10.87: fuente de 4∠0° A, 8 Ω, −j4 Ω, 2 Ω, j6 Ω, 1 Ω, −j2 Ω, j10 Ω y fuente de 2∠0° A; nodos V1, V2 y V3.](img/cap10/fig-10-129.png)

*Figura 10.129* Para el problema 10.87.

**10.88** Use *PSpice* para hallar $v_o$ e $i_o$ en el circuito de la figura 10.130, abajo.

![Circuito del problema 10.88: fuente de 6 cos 4t V, 4 Ω, capacitor de 20 mF, fuente dependiente de tensión 0.5v_o con la corriente i_o, fuente dependiente de corriente 4i_o, 10 Ω, bobina de 2 H y capacitor de 25 mF con la tensión v_o.](img/cap10/fig-10-130.png)

*Figura 10.130* Para el problema 10.88.

### Sección 10.9 Aplicaciones

**10.89** El circuito del amplificador operacional de la figura 10.131 se llama *simulador de inductancia*. Demuestre que la impedancia de entrada está dada por

$$
\mathbf{Z}_\text{en} = \frac{\mathbf{V}_\text{en}}{\mathbf{I}_\text{en}} = j\omega L_\text{eq}
$$

donde

$$
L_\text{eq} = \frac{R_1R_3R_4}{R_2}C
$$

![Simulador de inductancia del problema 10.89: dos amplificadores operacionales con R1, R2, R3, C y R4 en cadena; fuente V_en con la corriente I_en.](img/cap10/fig-10-131.png)

*Figura 10.131* Para el problema 10.89.

**10.90** En la figura 10.132 aparece una red de puente de Wien. Demuestre que la frecuencia a la que el desplazamiento de fase entre las señales de entrada y de salida es de cero es $f = \frac{1}{2}\pi RC$, y que la ganancia necesaria es $\mathbf{A}_v = \mathbf{V}_o/\mathbf{V}_i = 3$ a esa frecuencia.

<!-- errata?: la fórmula impresa "f = ½π RC" debería ser f = 1/(2πRC), como en la ecuación (10.14). -->

![Red de puente de Wien del problema 10.90: fuente V_i, ramas con R y C en serie, R y C en paralelo, R1 y R2; tensión de salida V_o entre los puntos medios.](img/cap10/fig-10-132.png)

*Figura 10.132* Para el problema 10.90.

**10.91** Considere el oscilador de la figura 10.133.

- *a*) Determine la frecuencia de oscilación.
- *b*) Obtenga el valor mínimo de $R$ con el cual la oscilación tiene lugar.

![Oscilador del problema 10.91: amplificador no inversor con 20 kΩ y 80 kΩ, y red de retroalimentación con 10 kΩ, bobina de 0.4 mH, capacitor de 2 nF y R.](img/cap10/fig-10-133.png)

*Figura 10.133* Para el problema 10.91.

<!-- p. 455 (PDF 483) -->

**10.92** El circuito oscilador de la figura 10.134 emplea un amplificador operacional ideal.

- *a*) Calcule el valor mínimo de $R_o$ que causará que ocurra oscilación.
- *b*) Halle la frecuencia de oscilación.

![Oscilador del problema 10.92: amplificador con 100 kΩ y 1 MΩ, y red de bobina de 10 μH, capacitor de 2 nF y 10 kΩ conectada a la salida a través de R_o.](img/cap10/fig-10-134.png)

*Figura 10.134* Para el problema 10.92.

**10.93** En la figura 10.135 se presenta un *oscilador Colpitts*. Demuestre que la frecuencia de oscilación es [e2d]

$$
f_o = \frac{1}{2\pi\sqrt{LC_T}}
$$

donde $C_T = C_1C_2/(C_1 + C_2)$. Suponga $R_i \gg X_{C_2}$.

![Oscilador Colpitts: amplificador inversor con R_i y R_f, y red de retroalimentación con los capacitores C2 y C1 a tierra unidos por la bobina L; salida V_o.](img/cap10/fig-10-135.png)

*Figura 10.135* Oscilador Colpitts; para el problema 10.93.

(*Sugerencia*: Fije en cero la parte imaginaria de la impedancia en el circuito de retroalimentación.)

**10.94** Diseñe un oscilador de Colpitts que opere a 50 kHz. [e2d]

**10.95** En la figura 10.136 se muestra un *oscilador Hartley*. Demuestre que la frecuencia de oscilación es

$$
f_o = \frac{1}{2\pi\sqrt{C(L_1 + L_2)}}
$$

![Oscilador Hartley: amplificador inversor con R_i y R_f, y red de retroalimentación con las bobinas L2 y L1 a tierra unidas por el capacitor C; salida V_o.](img/cap10/fig-10-136.png)

*Figura 10.136* Oscilador Hartley; para el problema 10.95.

**10.96** Refiérase al oscilador de la figura 10.137.

- *a*) Demuestre que

  $$
  \frac{\mathbf{V}_2}{\mathbf{V}_o} = \frac{1}{3 + j(\omega L/R - R/\omega L)}
  $$

- *b*) Determine la frecuencia de oscilación $f_o$.
- *c*) Obtenga la relación entre $R_1$ y $R_2$ para que la oscilación ocurra.

![Oscilador del problema 10.96: amplificador no inversor con R1 y R2, y red de retroalimentación con R y L en serie y R y L en paralelo; tensión V_2 en la entrada no inversora y salida V_o.](img/cap10/fig-10-137.png)

*Figura 10.137* Para el problema 10.96.

<!-- p. 456 (PDF 484) -->
