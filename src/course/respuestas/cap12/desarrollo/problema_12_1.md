*Planteo.*
Un generador trifásico balanceado conectado en estrella tiene una tensión de línea $\mathbf{V}_{ab}$ de 400 V.
Se piden las tres tensiones de fase $\mathbf{V}_{an}$, $\mathbf{V}_{bn}$ y $\mathbf{V}_{cn}$ en secuencia abc y en secuencia acb.
Se toma $\mathbf{V}_{ab} = 400\angle 0^\circ\,\text{V}$ como referencia; los valores son eficaces, como en todo el capítulo, aunque las relaciones valen igual para valores pico.

*Ecuaciones.*
En una estrella balanceada la tensión de línea es $\sqrt{3}$ veces la de fase y está desfasada $30^\circ$: en secuencia abc adelanta a la de fase, y en acb la atrasa.

$$
\mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle 30^\circ \ \ (\text{abc}),
\qquad
\mathbf{V}_{ab} = \sqrt{3}\,\mathbf{V}_{an}\angle -30^\circ \ \ (\text{acb})
$$

En abc, $\mathbf{V}_{bn}$ atrasa $120^\circ$ a $\mathbf{V}_{an}$ y $\mathbf{V}_{cn}$ la adelanta $120^\circ$; en acb los giros se invierten.

*Solución.*
El módulo de fase es $400/\sqrt{3} = 230.940\,\text{V}$.
a) En secuencia abc, $\mathbf{V}_{an} = 230.940\angle -30^\circ\,\text{V}$, y con los giros

$$
\mathbf{V}_{an} = 230.94\angle -30^\circ\,\text{V}, \quad \mathbf{V}_{bn} = 230.94\angle -150^\circ\,\text{V}, \quad \mathbf{V}_{cn} = 230.94\angle 90^\circ\,\text{V}
$$

b) En secuencia acb, $\mathbf{V}_{an} = 230.940\angle 30^\circ\,\text{V}$, $\mathbf{V}_{bn}$ la adelanta $120^\circ$ y $\mathbf{V}_{cn}$ la atrasa $120^\circ$:

$$
\mathbf{V}_{an} = 230.94\angle 30^\circ\,\text{V}, \quad \mathbf{V}_{bn} = 230.94\angle 150^\circ\,\text{V}, \quad \mathbf{V}_{cn} = 230.94\angle -90^\circ\,\text{V}
$$

*Verificación.*
Diferencia de fasores en forma rectangular.
En abc, $\mathbf{V}_{an} - \mathbf{V}_{bn} = (200 - j115.470) - (-200 - j115.470) = 400\,\text{V}$; en acb, $(200 + j115.470) - (-200 + j115.470) = 400\,\text{V}$: las dos ternas dan la $\mathbf{V}_{ab}$ de partida.
En los dos casos las tres tensiones de fase suman cero, como corresponde a una terna balanceada.
