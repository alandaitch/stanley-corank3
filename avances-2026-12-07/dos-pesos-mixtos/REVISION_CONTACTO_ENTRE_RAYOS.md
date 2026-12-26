# Revisión del contacto entre rayos

26 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.

No hay prueba general. Ningún humano revisó este texto.

## 1. Primera lectura

Revisé [Contacto entre rayos](CONTACTO_ENTRE_RAYOS.md), §§1–7.
No encontré objeciones.

**Ventana.**
La parte radial es la última y positiva.
Por tanto los cortes propios son todos los finales de segmento de $A_u$, incluido su total.
En el tercer permiso, la altura inicial $C+d$ está en $[s,s+C]$ para todo corte del siguiente entre $d$ y $C+d$.
Para los demás cortes, el tramo inicial junto con los segmentos cortos alcanza al menos el total de la lista siguiente por la cota sobre la cola larga.
El salto desde el prefijo anterior a $s$ cuesta a lo sumo $C+1$ y la integridad da la cota pedida.
Si ambos sistemas de cortes son múltiplos de $g$ el mismo argumento funciona con $C+g$.
El orden se fija simultáneamente.
En la familia del §4 las comparaciones internas admiten cualquier orden.
Como los rayos tratados tienen al menos dos puntos, los requisitos sobre la primera y última listas no chocan.

**Versión por marcas.**
Para un segmento de la columna siguiente con techo $s$, en la misma fila el techo anterior no supera el primer corte que alcanza $s$.
La diferencia horizontal de extremos derechos es el peso del segundo punto.
Así la ventana permite comparar las marcas asignadas a celdas vecinas.
La esquina del rectángulo se alcanza dentro de él y ninguna marca dominante tiene suma menor.
El polinomio de edades en ese rectángulo es el producto de las dos cadenas de longitudes dadas por los lados.
En una exterior separando el primer punto del resto se obtiene un producto por paso hasta dejar un único punto.
El telescopaje del §3 y [Marcas](../../continuacion-ponderada/raiz/MARCAS.md) dan la serie correcta.

**Familia de planos.**
La cota sobre las correcciones binarias es estricta porque $\sum_{k=0}^{aq}2^k=V/2-1$.
La suma posterior real de una transversal es menor que $TV D_i$.
Por eso se pueden poner primero los puntos distinguidos y verificar los pasos interiores por el segundo permiso.
Al llegar desde el rayo previo, salvo el segmento del punto distinguido quedan como mucho $r-1$ segmentos largos.
Sus colas suman menos que $(r-1)TV D_i$.
El peso del punto distinguido paga estas colas sin que haga falta pagar los otros puntos.
La base queda con una proyección en el orden de las $q$ partes $b$ y la parte final $c$.
Verifiqué ese orden en el cierre del §5 de [Rayos pesados](RAYOS_PESADOS.md).

**Comparaciones.**
Fuera del cruce original solo la recta hacia ese cruce podría dar un rayo unitario.
En el cruce original al menos dos índices consecutivos de los cuatro primeros deben quedar fuera de la posición inicial en el orden propuesto.
La pareja sirve en cualquier sentido.
Basta acotar $D$ por debajo por el máximo real del posterior.
El salto entre los dos mayores pesos del anterior es positivo y menor que esa cota.
Por tanto falla tanto la suma exigida como la divisibilidad.
La razón entre máximos es menor que $r+1<q-1$, de modo que tampoco alcanza la cota de la segunda alternativa de Rayos pesados.

**Imposibilidad en un eje.**
En dos salidas livianas iniciales las ventanas de ancho uno son disjuntas porque cada clase del segundo punto pesa por lo menos dos.
Hay igual cantidad de cortes.
El emparejamiento forzoso, incluyendo los extremos, identifica las partes pesadas de todas las clases mediante la reducción módulo $T$.
La unicidad de sus conjuntos deja dos rectas distintas con ambos centros, imposible.
Para un paso pesado a liviano se ha perdido a lo sumo un liviano.
Fuera del cruce, $q>2a+2$ implica $b>a+3$, así que el corte $k=a+2$ satisface
$$
                   (k-1)b < kb-k-1\le s\le s+1\le kb-2<kb-1
$$
en residuos, con $s$ el extremo inicial de la ventana.
En el cruce, $2q-2a-1>q$ y $2q-a<2q-1$ excluyen la segunda ventana.
Debe intentarse un paso a liviano antes de alcanzar rango dos porque los livianos salvo uno siguen teniendo rango tres.

## 2. Comprobaciones y segunda lectura

Preparé un [programa independiente](revision_contacto_entre_rayos/control.py) con [registro](revision_contacto_entre_rayos/control.log).
Para los órdenes dos y tres de planos sobre cuerpos primos calculé distancias de marcas sobre 277 y 9.365 celdas respectivamente.
Las comparé con las series de las exteriores.
En los órdenes $11,13,17,19$ tomé nueve combinaciones permitidas con $4\le a\le6$.
Permuté los rayos, los puntos de cada rayo y los índices de las correcciones binarias con semilla fija.
Verifiqué todas las ventanas, los recuentos de partes largas, los dos obstáculos por residuos y todos los órdenes de los $a$ rayos tratados para la comparación de máximos con Rayos pesados.

Luego revisé el §8 y el programa del autor.
Comprobé los cálculos que incorporan la base, la dilatación del cruce y las inserciones.
Reproduje el registro del autor y el mío sin diferencias.
Los controles concuerdan con las pruebas.
