# Revisión de las torres por corridas

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera vuelta

Revisé [Torre por corridas](TORRE_POR_CORRIDAS.md) usando la versión de [Prefijos dobles](PREFIJOS_DOBLES.md) en la que se asignan largos exactos en la primera ronda.
La primera condición del nuevo criterio se impone solo si hay una ficha del correspondiente valor en $P$.
La condición sobre $S$ se impone solo antes de alcanzar las etiquetas iguales a $k$.

**Orden de las fichas.**
Antes de decidir en $j$ hay exactamente $U_{j+1}$ fichas altas ya tratadas.
Las demás fichas empleadas pertenecen a corridas completas y cuentan $j+1$ por corrida.
Se obtiene (2) y el número de fichas de $j$ disponibles es exactamente $c_j-d'$.
Una meseta positiva requiere al menos una ficha y deja disponible el descenso de una unidad porque $d''<c_j\le c_{j-1}$.
En una etapa con meseta, las corridas completas anteriores a ella consumen $jd''$ valores menores que $j$.
Sin meseta, antes de la última ficha $j$ se consumieron $j(c_j-1)$ valores inferiores.
Esto también vale si todas las fichas $j$ ya se usaron en corridas más altas.
La última de ellas no puede preceder a otra ficha superior, pues todas las corridas consumen un $j$ y se sigue trabajando con valores decrecientes.

Las repeticiones positivas solo ocurren en mesetas.
En una meseta de $j$ la regla de redondeo obliga a que la primera ficha esté estrictamente después de $T_{j+1}$.
El mínimo con $c_j$ no trunca ese redondeo cuando hay meseta.
La cota en (4) obliga a que todas las repeticiones terminen a tiempo.
Por tanto la proyección está cubierta, y cada esquina deficiente se alcanza en el piso correspondiente.

**Primer extremo.**
En las etapas de ajuste todos los redondeos anteriores usan un numerador a lo sumo $X_{j+1}$ y un denominador al menos $j+1$.
Los mínimos con las cantidades disponibles solo disminuyen la cota.
La desigualdad (1) cubre $j\min(c_j-1,d'')$.
En la cola de descensos completos la etiqueta vale $k$, de modo que no hay que terminar el descenso en un piso de la pila.

**Segundo extremo.**
Cuando hay una ficha $j$ en $P$, se tiene $R_{j-1}>k$.
Las filas de [Prefijos dobles, §2](PREFIJOS_DOBLES.md) aseguran que los índices anteriores a $r$ llegan a su cota de filas, y los posteriores pagan el resto exacto antes de llegar a ella.
De los que podrían elegirse de ambas formas solo queda $r$.
Se tiene así una cola final de descensos completos.
La cota usada en esa cola sigue de sumar los tamaños de los rayos en $P$ y usar $A\ge s+2$.

Fuera de la cola, el numerador de cada actualización no trivial es $T_\ell-U_\ell(P)$, con $j+1\le\ell\le B$.
En $\ell<B$ la primera cadena pagó $k$.
En $\ell=B$ el pago pudo ser menor.
Si hay segunda etiqueta, el de la primera alcanzó al menos $k-(\ell-1)$ por la regla explícita para $c_i$.
La exigencia de un número positivo de actualizaciones da $D_{\ell-1}>k-(\ell-1)$.
Contando incidencias con las secundarias fuera de $P$ se deduce que al menos $2(\ell-1)+1$ de ellas alcanzan ese nivel.
Cada una aporta por lo menos uno a $D_{j-1}-D_{\ell-1}$.
Incluso con la corrección posible $\delta\le\ell-1$, el numerador queda a lo sumo $Y_j-j$.
Por el redondeo, $jd''\le Y_j$.
Quedan verificadas las dos paredes y las condiciones de pegado.

**Ejemplo.**
Cada uno de los tres puntos retirados del común está en $m$ rectas que evitan los centros, sin repetición entre los tres haces.
Resultan las cantidades $3m$ y $m^2-4m$ de la nota.
En $P$ quedan $m-1$ rayos de tamaño $m$.
Se obtienen las fórmulas para $R_s$, $D_s$ y $C_s(P)$.
La diferencia $(m-1)^2-(R_s-k)$ vale $m-2>0$.

## 2. Control y segunda vuelta

Preparé el [programa](revision_torre_por_corridas/control_torres.py) y el [registro](revision_torre_por_corridas/control_torres.log) antes de consultar los del autor.
Importa la generación de geometrías y las cadenas de [mi control de Prefijos dobles](revision_prefijos_dobles/control.py).
Para la torre agrega corridas de una en una mientras haga falta alcanzar la posición anterior o se exija descenso completo.
Para ambas caras comprueba multiconjuntos, monotonicidad de la altura de la pared, dominación de cada piso y ubicación y altura exactas de cada esquina deficiente.

En muestras de restricciones de planos proyectivos sobre los cuerpos primos de órdenes 3, 5, 7, 11 y 13, incluido el ejemplo de la nota en los cuatro órdenes aplicables, se usaron 1.623 configuraciones admitidas.
Hubo 1.139 etapas de ajuste y se comprobaron 1.147 esquinas deficientes del lado de $p$ y 19 del lado de $q$.
En 120 casos fallaba el criterio de descensos completos para las mismas listas y orientación.

En segunda vuelta verifiqué la precisión del §2 sobre la última ficha ya usada.
Revisé el control numérico de los dos extremos y el ejemplo adicional con segunda cadena $(14,12,1)$.
Reproduje sin diferencias ambos registros.
No encontré objeciones.
