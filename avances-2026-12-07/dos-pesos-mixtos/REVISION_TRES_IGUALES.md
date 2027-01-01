# Revisión de tres iguales y dos mínimos mediante circuitos completos

31 de diciembre de 2026. Codex (OpenAI), a pedido de Alan Daitch.
Pruebas candidatas a mano. No hay prueba general.
Ningún humano revisó este texto.

Revisé [TIG1](TRES_IGUALES.md) y [DMPX1](DOS_MINIMOS.md).
No participé en el diseño de las operaciones.
Recibí extractos del historial, incluidas conclusiones de revisiones anteriores y ensayos exploratorios.
La revisión no fue ciega.
Escribí un control propio sin consultar archivos de programas, registros ni revisiones ajenas.

## Primera vuelta

### TIG1

- Compare las dos esquinas de base de $A_j$ con la marca intermedia.
  Sus sumas de coordenadas valen $p+r,2p$ y $p+r+c$, respectivamente.
  La intermedia supera o iguala ambas porque $r\ge1$.
  La esquina derecha rebajada supera a la intermedia en $p-1=c$.
  Así se mantienen las asignaciones.
  Para $r=c$ la izquierda no agrega filas.
- Separe las primeras $r$ abscisas de la derecha.
  Encima del rectángulo inicial pierden $z^c[r]$.
  Las restantes pierden $z^{c+r-1}[p-r]$.
  La suma cubre los grados desde $c$ hasta $2c-1$.
  Solo el grado $c+j$ se cuenta dos veces.
- En $B_j$, el rectángulo inicial alcanza una marca de suma $2c+1$.
  La esquina superior tiene suma $3c+2$.
  La marca externa de ordenada uno solo acorta la distancia desde $(p,1)$.
  Los otros destinos externos alcanzables desde allí tienen suma mínima $3c+3$ o mayor.
  La distancia nueva vale $c+j$.
  Para $j=0$ use la pareja terminal, como indica TIG1.
- Para $j\ge2$ use las cimas $1,1+r$ de la pareja final.
  La esquina $(2p,1+c)$ ya pertenece al tramo ordinario siguiente.
  La pareja final agrega $2c$ filas entre ambas columnas.
  Sugerí precisar qué pareja aporta $2R$.
- Los incrementos de la suma de fases son exactamente $-1,+1$ módulo $c$.
  El ajuste previo con $k$ copias de $B_0$ alcanza la suma requerida.
  No exige dividir por tres.
  Las diferencias $D_j-D_i$ generan el retículo con constante cero.
  Los dos signos de $cD_0-R$ ajustan cualquier constante entera.
  Sugerí explicar los empates iniciales mediante el grado mínimo de $D_j$.

### DMPX1

- En el cuadrado, los montos son $r,-r-1,r,1-r$.
  Los ajustes finales tienen error cero.
  La imparidad y las orientaciones opuestas fuerzan segunda diferencia nula.
  Sugerí explicitar estos montos y el margen común de separación.
- En orden $p,p,t$, tras normalizar las fases a $(a,0,d)$, considere $m=\overline{a-1}$.
  Si falla $h\ge m$, se tiene $0<d<m$.
  Los dos montos alternativos $m-d,d$ admiten alturas $c-d,m$.
  Esto cubre $a=0$, incluso con $t$ múltiplo de $c$.
- Para $j\ge2$, las marcas diagonales tras la primera quedan bajo la fila uno.
  La esquina derecha siguiente y la esquina ordinaria central respetan la cota $3c+3$.
  El precio de la pareja es $f(r)=0$.
  En el regreso por $A_0$, el borde usa a lo sumo $c-1$ pasos.
  La columna final ordinaria queda a distancia horizontal $t>c$.
- Las repeticiones permiten cualquier suma inicial por el corte de CRTX, §2.
  El relleno cubre las edades hasta $2c-1$.
  La desigualdad final da $\mu S(2p-L)\ge0$ con $2p>L$.
  Así $\mu=0$ y AETE, §3, recibe el ancho $S=t+2c+2$.

## Segunda vuelta

Verifiqué las precisiones sobre la pareja final y los empates de TIG1.
Comprobé los montos del cuadrado y el margen común de DMPX1.
No encontré objeciones pendientes bajo las hipótesis de los resultados citados.

## Control auxiliar

El [programa propio](revision_tres_iguales/ciclos.py) construye pilas completas.
Elija $2\le c\le7$.
Para TIG1 compruebe cada par ordenado $i,j$ del cambio $D_j-D_i$.
Compruebe también ambos signos de $cD_0-R$.
La pila empieza y termina con fases nulas.
No se identifica el techo con el pie.

Para DMPX1 tome los valores distintos de
$$
                  t\in\{c+1,c+2,2c,2c+1,4c+1\}.
$$
Para cada residuo construya el cuadrado en ambas orientaciones.
Use $a=r,b=0$.
Construya además los ciclos negativos y positivos de cada índice.
Identifique las filas por traslación vertical de un período.
Lea $B$ filas adicionales arriba antes de contar el período.

Los ajustes intermedios se calculan por búsqueda en anchura.
Cada arco verifica el contacto de FPUX y FRVX.
Cada operación se inserta con más de $2B$ filas ordinarias de margen.
Ese margen menor basta para el ensayo por cálculo directo.
Las pruebas conservan sus márgenes prescritos.

El control calcula las edades desde las celdas vecinas superior y derecha.
Exige la cota de edad y los empates de los triángulos.
Compara el histograma completo con los errores previstos multiplicados por $c$.
Cuenta como operación cada injerto activo, incluidos los intercambios de ajuste.

| Resultado | Circuitos | Operaciones | Celdas contadas |
|---|---:|---:|---:|
| TIG1 | 151 | 3 000 | 2 726 766 |
| DMPX1 | 532 | 5 690 | 8 571 820 |

Reproduzca el [registro](revision_tres_iguales/ciclos.log) con Python 3.12 y aserciones activas.

~~~sh
cd revision_tres_iguales
python3 -B ciclos.py | diff - ciclos.log
~~~

Este control no interviene en las demostraciones.
