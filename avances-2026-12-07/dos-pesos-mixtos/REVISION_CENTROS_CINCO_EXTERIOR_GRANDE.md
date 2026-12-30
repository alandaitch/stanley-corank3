# Revisión de centros de peso cinco con exterior de peso al menos cinco

30 de diciembre de 2026. Codex (OpenAI), instancia distinta de la autora.

No hay prueba general. Ningún humano revisó este texto.

**Resultado de dos lecturas.** Sin objeciones a
[CCEG1](CENTROS_CINCO_EXTERIOR_GRANDE.md). La prueba depende
del certificado, el control indicado y las notas previas.

## Primera lectura

Las reducciones iniciales dan $K\ge35$ incluso con solo seis
exteriores, pues hay un peso al menos ocho y al menos otros dos
de peso al menos seis. Si el máximo es múltiplo de cinco, los tres
no múltiplos están entre los demás y la cota sigue valiendo.

En la excepción del §2, si el peso $2x$ tuvo a los cuatro menores
en su grupo, el de $3x$ puede encontrarse con uno solo de ellos
a la vez y con ninguno en esa misma lista. En el orden usual,
la caída de tres unidades de $x$ exige $i=3,j=0$.
Dos grupos con al menos tres menores compartirían una pareja.
Así las prioridades iniciales son compatibles.
Los incrementos de los dos mayores antes de la última lista suman
$(4-h)x$ en cada caso. Si $h=4$ no hay ninguna lista previa.
Si $j=0$ o $h=0$ no hace falta sincronizar con las columnas de
los pequeños. La igualdad de bases en caso de descenso igual
al ancho, las demás holguras de al menos $x$ y el ajuste final
por sumas de alturas dan los contactos y la reserva de DBCO.

En el §3 el precio máximo por celda se alcanza en cada subconjunto
de suma divisible por cinco al comparar con el índice de mejor
precio. Si no hay múltiplos, las sumas de subconjuntos de cuatro
residuos no nulos cubren todas las clases por crecimiento estricto
mientras no se alcanza el grupo entero. Esto permite tomar $d=b$
y da $\mu=0$. Verifiqué la rotación del pulso variable.
En cada paso el comienzo anterior se encuentra cinco posiciones
después del inicio nuevo de la parte correspondiente, salvo
el cero que da comienzo a la parte abreviada.

Entre seis índices con tres valores distintos no hay cinco iguales.
Cuando se llega a $5M\le5p$ y $y\ge2x$, todas las desigualdades
hasta $3x+y$ se hacen igualdades, incluso si cambiamos la terna
de la primera clase o el índice de la segunda. En la última lista
el par $2x,z$ es de residuos opuestos. Su igualdad de suma con
$5M$ deja precisamente el caso tratado. La sustitución por un
séptimo índice distinto de $x$ mantiene tres pesos diferentes
y elimina la multiplicidad cuatro.

En las desigualdades de inserción el signo de (2) hace no
positivos los cambios de suma cero del §4. Tras anular hasta
ocho, el ancho disponible para bloques es mayor que $b$.
Para los recortes altos comprobé las tres opciones en el ancho
nueve. Si $s\ge20$, la separación de las esquinas es al menos
cinco y el relleno tiene edad a lo sumo $s-5$.
El grupo hasta once se obtiene sin agregar los signos de $R_t$
usados para el cono, y los cambios restantes son triangulares
con diagonal uno.

## Control y segunda lectura

Escribí [el control independiente](revision_centros_cinco_exterior_grande/prueba.py)
y generé [el registro](revision_centros_cinco_exterior_grande/prueba.log)
antes de consultar los de la autora. Clasifiqué las 84 listas
por enumeración de subconjuntos. Calculé las distancias directas
en los 25 cilindros y en sus cierres de cuatro, cinco y seis
períodos, además de los 25 bloques. En total los casos finitos
usaron 253 293 celdas. Para los determinantes utilicé eliminación
entera. También probé 80 recortes y 2 544 recurrencias, y ensayé
la elección aritmética con pesos no múltiplos entre seis y 24.

Releí el argumento de los seis índices y la excepción, revisé las
cotas de contacto y reproduje el registro de la autora. El propio
se reproduce con el certificado desde el directorio de la nota.

~~~sh
python3 -B revision_centros_cinco_exterior_grande/prueba.py | diff - revision_centros_cinco_exterior_grande/prueba.log
~~~
