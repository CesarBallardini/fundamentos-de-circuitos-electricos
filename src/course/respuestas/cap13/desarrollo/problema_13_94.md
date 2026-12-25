*Planteo.*
Un transformador ideal de 440/110 V se conecta como autotransformador de 550/440 V: los dos devanados se ponen en serie, la entrada de 440 V se aplica al devanado de 440 V y la salida se toma sobre la serie.
Hay cuatro maneras de unir un borne de un devanado con uno del otro; dos son correctas y dos no.
Se pide la tensión de salida de a) una conexión incorrecta y b) una correcta.

*Ecuaciones.*
Con 440 V en el devanado de alta, el de baja tiene 110 V, con el $+$ en su punto si el de alta lo tiene en el suyo.
La salida es la suma de las dos tensiones si los devanados quedan en serie aditiva (el borne sin punto de uno con el borne con punto del otro) y la diferencia si quedan en serie opuesta:

$$
V_{salida} = 440 \pm 110
$$

Dos de las cuatro uniones posibles dan la serie aditiva y dos la opuesta.

*Solución.*
a) Conexión incorrecta (opuesta):

$$
V_{salida} = 440 - 110 = 330\,\text{V}
$$

b) Conexión correcta (aditiva):

$$
V_{salida} = 440 + 110 = 550\,\text{V}
$$

que es la relación 550/440 pedida.

*Verificación.*
Razón: $550/440 = 1.25 = 1 + 110/440$, la de un autotransformador elevador con la parte serie de 110 V sobre la común de 440 V.
Si en cambio se aplican 550 V a la serie, la conexión correcta da 440 V en el devanado de alta, y la incorrecta, que divide los 550 V en partes que se restan, le aplica $440 \cdot 550/330 = 733.333\,\text{V}$, muy por encima de su tensión nominal.
